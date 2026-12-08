# Cross-domain report: Mass-claims civil procedure (US multidistrict litigation and bellwether trials, German KapMuG model proceedings, English Group Litigation Orders)

## 1. The problem without computing terms

**The system:** Forty identical, independent gatherers each answer a steady stream of arrivals, about twenty-five thousand per second in total at the busiest times, and every arrival needs one of a few thousand distinct items. There are two places to get an item. A near shelf hands over a ready copy almost instantly (about two units of time). A single deep source can make a fresh copy, but each fresh copy takes about sixty times longer (around one hundred and twenty units) and occupies part of the source's limited working capacity while it is made. Copies on the near shelf are thrown away a fixed five minutes after they are placed there. A small number of items are wanted far more often than the rest.

**The tension:** When a heavily wanted copy disappears from the shelf, every gatherer who needs it in the next instant finds the shelf empty at the same moment. None of them knows the others are also empty-handed, so hundreds go to the deep source at once and ask it to make the same item. The deep source's capacity is overwhelmed, the time to answer anything stretches from about forty units to about three thousand, and arrivals that wait too long give up and immediately arrive again, adding to the pile. The system takes thirty to ninety seconds to settle. The worst episodes follow a deliberate change to one attribute of many popular items: all of their shelf copies are removed together, so many simultaneous rushes start at once, several times a day.

**What has been tried and why it fails:** (1) Making each shelf copy's lifetime a little random so they do not all vanish together. This spreads out ordinary expiry, but does nothing when many copies are removed deliberately at the same instant. (2) A single shared token per item that a gatherer must hold before asking the deep source; only the holder may ask. The place that hands out tokens becomes its own crowded chokepoint and adds a delay to every empty-shelf event, even calm ones. (3) Each gatherer remembers that it has already asked for an item and makes its own later arrivals wait for that answer. This helps inside one gatherer but not across forty, who still do not know about each other.

**Constraints:** One attribute of each item (its price) must be correct within ten seconds of being changed at the source; everything else about a copy may be a few seconds out of date. The deep source's capacity cannot be increased for now. The forty gatherers are interchangeable and keep nothing of their own between arrivals; any of them may get any arrival.

**What "solved" would look like:** After a bulk change to popular items, answer times stay close to their normal forty units, the deep source's load rises by a small, bounded amount instead of spiking, no item is made more than a handful of times at once, and changed prices are visible everywhere within ten seconds.


## 2. Candidate domains

# Candidate domains (most unexpected first)

_Produced by a fresh subagent that saw only 1_abstract.md._

1. **Balinese subak water-temple irrigation scheduling** (unexpectedness 9, fit 5). Terraces sharing one river; priests stagger flooding calendars so peaks never coincide.
2. **Mass-claims civil procedure (US multidistrict litigation, bellwether trials, German KapMuG model proceedings, English Group Litigation Orders)** (unexpectedness 9, fit 8). One event makes thousands of plaintiffs bring the same question to scarce courts at once; cases are consolidated and stayed, one model case is decided, all waiting cases adopt the ruling.
3. **Fisheries: derby fisheries to individual quotas (Pacific halibut, 1995)** (8, 6). A shared season opening swamps processors; quotas remove the shared start.
4. **Honeybee forager-receiver coordination (tremble dance, stop signal)** (8, 6). Waiting time itself is the decentralised backpressure signal.
5. **Synaptic vesicle pool dynamics** (7, 6). Tiered pools and short-term depression protect the slow refill.
6. **Pancreatic beta-cell biphasic insulin secretion** (7, 5). A ready store answers the spike, a rate-limited supply follows.
7. **Press pool reporting** (7, 8). A rotating pool reporter gets the scarce access and files one report everyone uses.
8. **Kitchen brigade: expediter call-outs, the "86" board, holding-time discard** (7, 8). One batch serves every waiting ticket; one board tells everyone an item is out.
9. **Artillery fire-direction centres** (7, 7). Duplicate calls for fire on the same target are merged into one mission.
10. **Bacterial quorum sensing** (7, 5). A decaying diffusible signal gives each cell an estimate of what the others are doing.
11. **Library course reserves and closed-stack paging** (6, 7). Pre-place copies before the assignment lands; batch retrievals.
12. **Hospital pharmacy anticipatory compounding, platelet inventory** (6, 6). Rolling pre-batching tied to expiry.
13. **Urban stormwater detention and flood routing** (6, 6). Hold locally, release at a capped rate, desynchronise tributaries.
14. **"TV pickup" forecasting on the GB grid (Dinorwig pumped storage)** (5, 8). Pre-arm reserve before a known synchronised event.
15. **Cold-load pickup after power restoration** (5, 9). Lost diversity after an outage; sectional re-energising and randomised reconnect.
16. **Air-traffic ground delay programs** (4, 7). Make the waiting happen at the cheap end.

Note: the subagent did not use web search; it asked that the named mechanisms be checked.


## 3. How Mass-claims civil procedure (US multidistrict litigation and bellwether trials, German KapMuG model proceedings, English Group Litigation Orders) handles it

# Mass-claims procedure: how one common question is kept from being decided thousands of times

_Produced by a fresh subagent that saw only the jargon-free description and the chosen field. It used web search for the 2024 KapMuG reform and the 2025 Delaware Zantac reversal. Lightly condensed from the original reply for this example; legal citations are as the subagent gave them and should be checked before being relied on._

## 0. The problem in the field's own terms

A single event (a product defect, a drug-safety signal, a false prospectus) produces N claimants whose claims share one or a few **common questions** (does the product cause the injury, was the prospectus false) plus **individual questions** (specific causation, damages, limitation). The claims land in K separate courts. Uncoordinated, each court must resolve the common question itself: expert discovery, a Rule 702 / Daubert hearing, a liability trial. Four pathologies follow:

1. **Duplicated work:** demand for common-issue rulings is about K·C, where C is the cost of one full ruling.
2. **Inconsistent answers** to the same question.
3. **Queue collapse:** judicial capacity is fixed in the short run, so affected dockets stretch from months to years.
4. **Protective refiling:** claimants afraid of limitation periods or being left out file more, sometimes duplicate, actions.

Surges are synchronised by a **trigger event** (a recall, an FDA safety communication, an IARC classification, an appellate ruling that reopens a settled issue).

All three systems below do the same thing structurally: **route every instance of the common question to a single decision-maker**, **hold or channel the individual cases** until that answer exists, then **propagate the answer** to every case (by binding effect, by precedent within the proceeding, or, in the US, by turning it into a settlement price).

## 1. US multidistrict litigation (28 U.S.C. § 1407) and bellwether trials

### Components

| Component | What it does |
|---|---|
| Judicial Panel on Multidistrict Litigation (JPML) | Seven federal judges; four must concur. Decides whether actions sharing common questions are centralised for pretrial, and picks the transferee district and judge. |
| Transferee judge | Full pretrial power over every transferred case: discovery, motions, Rule 702 rulings, summary judgment. |
| Plaintiffs' leadership | One team litigating for all plaintiffs, paid from a common benefit fund (an assessment on all recoveries). |
| Master/short-form complaints, Plaintiff Fact Sheets, census and Lone Pine orders | Standardise pleadings, extract individual data cheaply, screen out unsupported claims. |
| Conditional Transfer Orders (JPML Rule 7.1) | Route later "tag-along" actions into the existing MDL almost automatically. |
| Bellwether trials | A few individual trials whose outcomes tell both sides what claims are worth. Binding only on the tried parties. |
| Settlement program (matrix, administrator, special masters) | Converts the information from rulings and bellwethers into a price per claim across the whole inventory. |
| Suggestion of remand (Rule 10.1) | Returns unresolved cases to their home courts at the end of pretrial. |

### Step by step

1. **Centralisation motion.** Any party may move the Panel, which sits about every two months. A pending motion **does not suspend** proceedings anywhere (Rule 2.1(d)): courts keep working while the routing decision is made, though many informally pause.
2. **The Panel decides** on number of actions and districts, discovery overlap, risk of inconsistent rulings, and whether lighter alternatives (informal coordination, first-to-file deference) suffice. With few actions it often says no.
3. **Tag-alongs reuse the decision.** Every later case raising the same question gets a Conditional Transfer Order from the clerk with no new hearing: 7 days to oppose, then it takes effect. Transferee judges also enter **direct-filing orders** so new cases skip the transfer step altogether. The marginal cost of routing case n+1 is a clerk's entry.
4. **The expensive common question is decided once, early.** One expert-discovery process and one Rule 702 hearing on general causation. This single ruling decides whether the whole inventory survives (Zantac 2022: experts excluded, federal docket ends; Roundup 2018: experts admitted, ~$10-11bn settlement).
5. **Inventory discipline.** Fact sheets, census orders, Lone Pine orders (show prima facie exposure and injury or be dismissed); new FRCP 16.1 (Dec 2025) encourages early vetting.
6. **Bellwethers.** Categorise the inventory by value drivers; pick a discovery pool (20-60) by random, party picks, or mix; try 4-10. Because of *Lexecon* (1998) the transferee judge cannot try transferred cases without consent, so results are **information**, not binding judgments. Courts reject extrapolating them to bind others.
7. **Settlement is the propagation step.** Verdict rates and award levels move both sides' estimates; a matrix settlement (base value by injury tier times adjustments) with **participation thresholds** (Vioxx: ~85% per category) and walk-away rights removes most claims. The "answer" each claimant receives is a price.
8. **Remand of the residue,** in waves rather than all at once. Historically only a low single-digit percentage of cases is ever remanded for trial.

**State courts** are outside the Panel's reach. Coordination is voluntary: joint Daubert hearings, cross-noticed depositions, shared document depositories, liaison judges.

## 2. German KapMuG model proceedings (capital-market claims)

Under the 2012 statute:

1. **Model-case application:** a party in a pending suit asks for a declaration on a defined question (Feststellungsziel).
2. **Publication in a public register** (Klageregister). This is how courts that do not know of each other learn the same question is pending.
3. **Quorum and priority:** if **nine further** applications on the same question are published within **six months**, the court that received the **first** application refers it to the higher regional court. First-in-time fixes the forum.
4. **Bar on parallel references** once one is published.
5. **Automatic stay:** every court with a dependent case must stay it of its own motion; those plaintiffs become summoned parties.
6. **One model plaintiff** is chosen.
7. **Registration without suing:** investors can register within six months, which suspends limitation without filing a suit (kills protective refiling).
8. **Model decision,** appealable to the Federal Court of Justice; **binds every dependent trial court and all summoned parties.** Stayed cases resume and decide only individual issues.
9. **Opt-out settlement** binds all unless **30% or more** opt out within a month.

**2024 reform** (from practitioner summaries): shorter deadlines; the appellate court issues its own opening order within about three months; **the automatic stay of all dependent cases was abolished** (only those who join or ask are stayed), deliberately trading some duplicated work for shorter waits.

## 3. English Group Litigation Orders (CPR 19 Section III)

Opt-in **group register**; one managing court; claims elsewhere transferred and stayed; a **cut-off date** after which nobody joins without permission (closes the cohort so the common-issue trial is not chasing a moving population); **test claims** tried on the common issues; judgment **binds everyone on the register** at the time it is given; common costs shared equally, each claimant severally liable, which deters weak claims.

## 4. Quantities and models

**Duplication model.** K fora, C = cost to resolve the common question once, c_t = cost to route one case into the aggregate, c_i = cost of individual issues.
- Uncoordinated: ≈ K·C + N·c_i
- Aggregated: ≈ C + N·(c_t + c_i) + setup

With c_t ≈ 0 once the routing decision exists, savings ≈ (K−1)·C, and **load on scarce capacity no longer depends on K**, the variable that explodes after a trigger.

**Docket as a queue.** Capacity μ, load λ, delay ~ 1/(μ−λ). A surge of C-sized cases pushes ρ = λ/μ past 1 and backlog grows without bound. Centralisation turns the surge into one large case plus N light ones.

**Magnitudes.** ~150-180 pending MDLs; MDL cases are roughly half to two-thirds of pending federal civil actions. 3M earplugs: ~250-300k claimants, 16 bellwethers, $6.0bn settlement (2023). KapMuG Deutsche Telekom: ~17,000 investors, about two decades end to end.

**How informative bellwethers are.** Each trial yields V = B·D, B ~ Bernoulli(p), D with mean μ_D and coefficient of variation c_D. Relative standard error of the mean with n trials:

  RSE ≈ √[(1−p)/p + c_D²/p] / √n

With p = 0.5, c_D = 1, n = 6: RSE ≈ 0.71. Six trials cannot pin the mean within ±70%. So bellwethers are treated as tests of themes and evidentiary rulings, not estimates; random selection is preferred over party picks. The variance itself prices risk into settlement: range ≈ [p̂·D̂ − k_P, p̂·D̂ + k_D].

**Thresholds and timers.**

| Instrument | Value | Function |
|---|---|---|
| Panel quorum | 4 of 7 | Routing decision |
| Conditional transfer | 7 days to oppose, 14 to move | Cheap default routing of latecomers |
| Pending motion | Does not suspend proceedings | No global halt during routing |
| KapMuG quorum | 1 + 9 applications in 6 months | Aggregate only when demand is shown |
| KapMuG settlement | Fails at ≥30% opt-out | Legitimacy check |
| KapMuG registration | 6 months, suspends limitation | Stops protective suits |
| GLO cut-off date | Set by court | Closes the cohort |
| MDL participation threshold | 85-95% | Defendant buys peace only at scale |
| Common-benefit assessment | ~mid-single to low-teens % | Funds the single common workup |

## 5. Feedback loops

- **L1 Filing → aggregation → cheaper filing → more filings (positive).** Centralisation drops a claimant's marginal filing cost near zero, attracting weak claims ("if you build it, they will come"). Damped by fact-sheet deadlines with dismissal, census and Lone Pine orders, cost-shifting, requiring applicants to already be litigants.
- **L2 Common ruling → value of the whole inventory (negative, very high gain).** One to three years after centralisation. One judge's error is copied into every case.
- **L3 Bellwether verdicts → valuation → settlement → inventory leaves (negative).** Oscillation risk: both sides manipulate the sample (dropping weak picks, settling strong ones). Damped by random selection, dismissal with prejudice for withdrawn picks, several trials before settlement.
- **L4 Limitation pressure → protective filing (positive).** Damped by KapMuG registration, tolling agreements, unfiled-claim registries, direct filing.
- **L5 Federal-state divergence → forum migration.** After federal Zantac exclusion, Delaware admitted the experts; Delaware's Supreme Court reversed in July 2025. No binding cross-system mechanism; the gap is permanent.
- **L6 Stay → waiting → settlement only after the top court rules (negative, very long delay).** The 2024 reform shortened it by ending the universal stay, at the cost of some parallel work.
- **L7 Cohort closure (negative).** Cut-off dates and joining windows stop the population shifting during the common-issue trial.

## 6. Trade-offs

1. **Individual control surrendered:** cases run by counsel and a judge the claimant did not choose. Accepted because the alternative is no timely adjudication.
2. **Correlated error:** one judge's mistake decides everything; the system gives up the diversification of K independent decisions, partially regained by interlocutory appeal and state-court parallelism.
3. **Delay for everyone:** early filers wait for the common answer; under the 2012 KapMuG every stayed case waited for the slowest part.
4. **Settlement, not adjudication:** grids are blunt; different merits get similar sums.
5. **Induced demand** (L1), and front-end screening costs to counter it.
6. **Fragmentation at the end:** unresolved cases flow back to many courts, returning some duplicated work.

## 7. Failure modes

- **Overload of the aggregate itself** (3M: hundreds of thousands of claims before one judge). Response: administrative dockets for unvetted claims, staged waves, special masters.
- **A wrong gatekeeping ruling** collapses or wrongly sustains the docket. Appeal takes years; state courts may diverge.
- **Bellwether manipulation.** Random selection, replacement protocols, more trials, or the judge threatens mass remand.
- **The aggregate is dismantled after cases waited in it.** Mass remand sends thousands back at once; courts remand **in waves** and settle first. Bankruptcy diversions (LTL/J&J talc) freeze the docket, and when dismissed tens of thousands of claims return together.
- **KapMuG non-formation** (quorum not reached: each court decides alone) and slowness (Telekom).
- **GLO cohort problems:** late claimants shut out; adverse-costs exposure.
- **Trigger events that reopen many issues at once.** The aggregate answers once (renewed motion, expanded question); newly filed or revived cases attach to the existing proceeding instead of each seeking its own ruling.

## 8. The non-obvious parts

1. **The transferee judge usually cannot try the cases,** and that limit shapes everything: bellwethers become information devices and the aggregate result is reached by consent and price.
2. **The expensive answer is computed once, early, on a narrow question.** Individual issues are deferred and often never adjudicated.
3. **Routing decisions are reused.** Most of the efficiency comes from making the n-th arrival cost a clerk's entry.
4. **Withholding a ruling is a design feature.** Stays keep many courts from running the same expensive process at once; delay to the individual is the price.
5. **Aggregation increases filings.** The mature problem is inventory quality, not deciding capacity.
6. **Binding non-participants is accepted,** defended by the right to opt out.
7. **Reform direction is contested:** Germany loosened its universal stay to cut waiting; the US tightened early vetting. Neither is shown to be the better setting.


## 4. Mapped back onto the software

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


## 5. Assumptions it breaks

# Assumptions this design violates

## 1. Assumptions broken, and where

| Assumption | Where the design breaks it |
|---|---|
| **Strict freshness / read-your-writes for cached data** | Stays serve a body known to be stale while a refresh is pending (2c), and wave recovery extends that (2f). |
| **One cached object per page (cache what you serve)** | The page is split into body and price, recombined on every read (2a). |
| **Cache-aside: writers invalidate, readers repopulate** | The price job writes new values directly; nothing is deleted on update (2b). |
| **Never compute the same thing twice** | Below the quorum, duplicate renders are allowed (2d). |
| **Fail fast** | A stuck refresh does not error; it keeps serving stale and hands over slowly in waves (2f). |
| **Centralised, explicit coordination (a lock service)** | Coordination lives inside the data itself (pending field), is optional, and only for hot keys. |
| **Deterministic recovery ("on failure, everyone retries")** | Who may take over is decided by hashing into waves. |

## 2. What each assumption protects against

- Strict freshness: users acting on wrong information.
- One object per page: consistency between parts, simpler reads.
- Cache-aside: writers not needing to know how readers render; no stale writes racing fresh ones.
- No duplicate work: wasted capacity.
- Fail fast: hidden failures, silent staleness that nobody notices.
- Centralised coordination: split-brain, two renders racing.
- Everyone retries: liveness; nothing stays stuck.

## 3. Hidden advantage, acceptable cost, or flaw?

- **Stale bodies: hidden advantage.** Your constraints say stale is fine except price, and price is now decoupled. Staleness converts a 120ms-each correlated demand into a 2ms read, which is the whole fix. Would change my verdict: evidence that non-price content (stock status, legal text) also needs freshness. Then that field joins the "narrow common question" set.
- **Split body + price: hidden advantage, small cost.** An extra cache read per request (~0.5-1ms, pipelined with the body read). It is what makes the 10-second price guarantee independent of the 5-minute body TTL. A real risk: body and price briefly disagree (e.g. a body that says "sale" with a non-sale price). Check whether any body text depends on price.
- **Writer populates: hidden advantage.** The writer has exactly the information readers would fetch at 60× the cost. Cost: the price job now depends on the cache being reachable. Mitigate by keeping Postgres as truth and a long backstop TTL on `price:{id}`.
- **Duplicates below quorum: acceptable cost.** Cold keys rarely collide; a handful of duplicate 120ms renders is far cheaper than a coordination hop on every miss. Flaw if your popularity curve is flat (many medium-hot keys). Verify with miss-per-key histograms.
- **Not failing fast: acceptable cost with a guard.** Silent staleness is the classic way this goes wrong. Guard below.
- **Coordination inside the data: hidden advantage.** It removes the separate lock hotspot and adds zero latency to calm misses. A race between two renders is harmless here (same output, last write wins with version check).
- **Wave recovery: acceptable cost.** Adds up to ~800ms of staleness on a stuck key; prevents a second stampede.

## 4. Guard rails

- Alert on `now - pending.since` p99 and on the age of the oldest served body for hot keys. Staleness must be visible, not silent.
- Hard ceiling: never serve a body older than, say, 15 minutes; past that, render inline even at Postgres cost.
- Price entries carry the version from Postgres; readers reject a price older than one they have already seen (monotonic).
- Track renders-per-key-per-minute. If it exceeds about 3 for hot keys, quorum or register logic is broken.
- Validate renders before publishing; keep the previous body for rollback (the field's missing "appeal").
- Watch bulk-update frequency over time (induced demand).

## 5. Verdict

Worth pursuing over the conventional approach (locks, jitter, more replicas), and cheaply testable. The single most important insight came straight from the field: **separate the narrow common question from the broad individual ones, decide the narrow one once and early, and let the rest wait.** Your stampede happens because a price change, a tiny common fact, forces a 120ms re-adjudication of the whole page on 40 servers at once. Pull price out, let the price job file it directly, and the bulk-invalidation stampede has nothing left to stampede on. The register/stay/quorum mechanics then handle ordinary expiry without a lock service. The conventional answer would have been "request coalescing with a distributed lock," which is exactly what already failed.
