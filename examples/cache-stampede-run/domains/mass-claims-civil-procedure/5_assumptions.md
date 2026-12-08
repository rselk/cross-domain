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
