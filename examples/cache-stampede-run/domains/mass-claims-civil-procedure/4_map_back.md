# Mapping mass-claims procedure onto the catalog cache stampede

## 1. Literal correspondence table

| Mass-claims procedure | Your system | Today |
|---|---|---|
| Trigger event (recall, safety notice) | The bulk price update that invalidates a batch of hot keys | Exists |
| Claimant | One incoming request for a product page | Exists |
| The K courts | The 40 API servers, each independently resolving a miss | Exists |
| The common question (general causation) | "What is the current price of product P?" | **Missing as a separate thing.** Today price is baked into the 120ms rendered page, so the common question and the individual question are fused. |
| Individual questions (damages, specific causation) | Everything else on the page: description, images, reviews, layout | Fused with price |
| C, cost of one full ruling | 120ms of Postgres work to render a page | Exists |
| c_t, cost of routing one case to the aggregate | Cost for a server to discover the key already has a pending refresh | **Missing:** a miss is a bare miss with no information |
| Public register (Klageregister) | A marker stored **in the cache entry itself** saying "refresh pending since t, version v" | **Missing:** invalidation DELETEs the entry, destroying both the old answer and any record that a question is pending |
| First-in-time rule fixes the forum | The first server to set the pending marker (an atomic set-if-absent on the entry) is the one that re-renders | Partly: the distributed lock tried this, but in a separate service |
| Bar on parallel references | Once the marker exists, other servers do not start their own render | Missing |
| Stay of dependent cases | Other servers keep serving the old body instead of going to Postgres | **Missing:** the old body was deleted |
| Registration that suspends limitation | Answer the request immediately (stale body) so the client's timeout never starts its retry clock | Missing |
| Quorum: 1 + 9 applications within 6 months | Coordinate only for keys that are hot: N misses within a window W | Missing; the lock coordinated every miss, which is why calm misses got slower |
| Conditional transfer order (tag-along joins with no new hearing) | A server that hits a pending marker joins it for free: one read, no extra round trip | Missing |
| Direct filing into the MDL | The price-update job itself enqueues the refresh, so readers never see a miss | Missing |
| Model decision binds all dependent courts | The single fresh render (or fresh price) is written once and every server reads it | Exists in spirit: that is what a cache is |
| Cut-off date / cohort closure | Requests that arrive after the refresh is published simply get the new version | Exists |
| Remand in waves | If the designated render fails, release waiting keys back to "anyone may render" in staggered waves, not all at once | Missing; today a failure is the stampede |
| Bellwether sample | A small random fraction of requests re-render early, before expiry, as a probe | Missing (jitter is a crude version) |
| Common-benefit fund | Accounting: one server pays the 120ms for everyone | Implicit |

## 2. The design, implemented faithfully

**a. Separate the common question from the individual ones.** Split the cached object into two entries: `page_body:{id}` (everything except price, TTL 5 min, may be stale by minutes) and `price:{id}` (tiny, a single indexed row, ~1-2ms of Postgres instead of 120ms). Each server assembles the final page at request time: body + price overlay. This is the field's central move: the expensive answer is computed once on a **narrow** question, and individual issues are deferred and often never re-adjudicated.

**b. The price update files directly into the aggregate.** The price-update job does not DELETE anything. For each changed product it writes the new value straight into `price:{id}` (it already has it in hand) and publishes nothing else. Price freshness is then bounded by the job's own write latency, far inside 10 seconds. No reader ever has a price miss caused by an update. The bulk-invalidation stampede, your worst case, disappears because the trigger event no longer removes anything.

**c. A register instead of a delete, for page bodies.** When a body must be refreshed (expiry, or a non-price content change), the entry is not removed. It gets a `pending` field: `{state: pending, since: t, by: server-17, v: 42}` alongside the old body. Readers:
1. See a fresh body: serve it.
2. See an expired body with no pending field: try set-if-absent on `pending` (the first-in-time rule). Winner renders; everyone else is a tag-along.
3. See `pending`: serve the old body immediately (the stay), plus fresh price from `price:{id}`. No Postgres call.

**d. Quorum before coordination.** Only use the register for keys with demand above a threshold, e.g. 10 misses within 1 second (the "1 + 9 within a window" rule). Cold keys skip coordination and just render: duplicated work is accepted below the quorum because it is cheap and rare. This removes the coordination tax from calm misses that sank the lock attempt.

**e. Suspend the limitation clock.** Because stayed requests return the old body at hit speed (~2ms + price lookup), no client timeout is reached and no retry is created. The positive feedback loop (L4, protective refiling) is cut at the source.

**f. Remand in waves on failure.** If `pending.since` is older than a deadline (say 2× the normal render time, ~250ms, or 1s to be safe) the proceeding is presumed failed. Instead of every server taking over at once, a server may take over only if `hash(server_id, key, epoch) mod W == current_wave`, with waves advancing every 100ms. Takeover load per stuck key is bounded at about 40/W servers per wave.

**g. Bellwethers.** A random 0.1% of hits on hot keys trigger an early background re-render before expiry (probabilistic early refresh). They are information about drift, not binding: the result only replaces the body if it differs.

**h. Bulk content changes get pre-armed.** For a known large non-price change, the change job pushes new bodies in batches at a capped rate (e.g. 200 renders/sec, well under Postgres's headroom), like the grid pre-arming for a scheduled spike, rather than deleting and letting readers find out.

Parameters to start with: body TTL 5 min + jitter (keep it); pending deadline 1s; quorum 10 misses/1s; waves W = 8 at 100ms; bellwether rate 0.1%; bulk push rate 200/s.

## 3. The awkward parts (keep them awkward)

1. **Knowingly serving a page you know is out of date.** The stay means a server holds a stale body and deliberately does not fetch a fresh one even though it could. In software this feels like a bug. In the field, withholding an answer is what prevents K courts from each running the expensive process. Your constraints explicitly allow stale bodies; only price must be fresh, and price is now decoupled.
2. **The writer doing the readers' job.** Cache-aside convention says writers invalidate and readers repopulate. The field's direct-filing order says the party with the information files where the answer will be decided. Your price job already holds the new price; making readers rediscover it from Postgres is pure waste.
3. **Accepting duplicated work below a quorum.** Engineers want "never compute the same thing twice." The field deliberately allows parallel, uncoordinated cases until demand passes a threshold, because coordination has a fixed cost. Your lock failed precisely by refusing to accept this.
4. **Binding servers that never asked.** A server that never missed still gets the model decision. Natural for a cache, but the mapping makes clear that the render is a single point of correlated error: a bad render poisons all 40 servers at once.
5. **The deciding body cannot produce the final output (Lexecon).** The refresh produces a body but not the final page; each server assembles body + price. Splitting one cached artifact into parts that are always recombined at read time looks like extra work per request. It is what lets the narrow, common answer be fresh while the broad one is stale.
6. **Deliberately slow, staggered recovery.** Waves mean a stuck key is served stale for up to W × 100ms longer than "everyone retry now" would. That looks like making things slower on purpose. It is what prevents the remand from becoming the next stampede.

## 4. What does not transfer

- **Consent and settlement pricing.** Your servers have no interests to negotiate; the propagation step is simply a write. Nothing to substitute.
- **Appeal.** The field corrects a wrong common ruling by appeal, slowly. Substitute: validate a render before publishing (schema check, sanity check on price vs `price:{id}`), and keep the previous body to roll back to.
- **Induced demand (L1).** Cheap stale serving could tempt the team to run bulk updates more often. Watch update frequency rather than assume it stays fixed.
- **The cohort problem across state and federal systems** maps to other caches (CDN, browser) that you do not control. The CDN must not cache price; if it does, the 10-second guarantee is outside this design.

## 5. First experiment

Smallest test of the core idea: change only the price-update job and the read path for price.
1. Add `price:{id}` entries, written by the price job on every update (no TTL-based expiry for price; long TTL as a backstop).
2. Read path: serve body from cache, overlay price from `price:{id}`.
3. Price job stops deleting page bodies on price-only updates.

Measure during the next bulk price update: Postgres CPU and QPS over the 2 minutes after the update, renders per key per update (target ≤ 2), p99 latency (target < 60ms), client retries, and time from price change to visible on all servers (target < 2s). If Postgres stays flat and prices are fresh, the narrow-common-question move is validated; the register/stay/quorum machinery is then for ordinary expiry only.
