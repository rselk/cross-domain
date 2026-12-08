You are translating a software engineering problem into a description that contains no computing concepts at all.

The description you write will be handed to people who have never seen a computer: a hydrologist, an immunologist, a forester, a choir director, a materials scientist. It must let them recognise the *dynamic* in their own world, without telling them where it came from.

## Rules

1. Use zero computing vocabulary. No servers, queues, APIs, threads, processes, databases, caches, requests, packets, messages, networks, clients, users, latency, throughput, memory, CPU, storage, code, data, bugs, deploys, services, nodes, clusters, keys, locks, transactions, or anything a reader could trace back to software. Also avoid business terms (customers, revenue, teams, managers, SLAs).
2. Describe the problem purely as physical or abstract tensions: flows, reservoirs, bottlenecks, contention for a shared resource, decay, drift, accumulation, signal-to-noise, delayed or missing feedback, oscillation, coordination between independent actors, partial or stale information, thresholds, cascades.
3. Keep every quantity that matters. If something happens 10,000 times a second, or one actor is 300x slower than the others, or information arrives 2 seconds late, say so in neutral units ("ten thousand arrivals per second", "a delay twenty times longer than the action it informs"). Ratios, rates, sizes and timescales are the most valuable part of the description.
4. Keep every hard constraint: what cannot be changed, what must never happen, what is allowed to be imperfect.
5. Name the actors generically ("many independent producers", "a single narrow passage", "a ledger that several parties write to"), never by their software role.
6. Do not propose solutions. Do not use metaphors that point at one specific field (do not say "like traffic" or "like a hospital"). Stay abstract so that many fields can recognise it.

## Output format

Return only the description, in this structure:

**The system:** what exists, what moves through it, and at what rates and scales.
**The tension:** the core dynamic that goes wrong, and under what conditions.
**What has been tried and why it fails:** in the same neutral language.
**Constraints:** what must hold, what can bend.
**What "solved" would look like:** an observable outcome, not a mechanism.

## The software problem

<problem>
Cache stampede on our product catalog service.

We run ~40 stateless API servers behind a load balancer, serving ~25k requests/sec at peak. Product data lives in Postgres; a Redis cache in front holds rendered product pages with a 5-minute TTL. A cache miss costs ~120ms of DB work; a hit costs ~2ms.

When a popular key expires, hundreds of servers miss at the same instant and all hit Postgres for the same rows. DB CPU spikes, p99 latency jumps from 40ms to 3s, timeouts trigger client retries, which make it worse. Recovery takes 30-90 seconds. It happens a few times a day, usually after a price update invalidates a batch of hot keys at once.

Tried: random TTL jitter (helps a bit, not for bulk invalidations), a distributed lock per key (lock service becomes its own hotspot and adds latency on every miss), and request coalescing per server (doesn't help across 40 servers).

Constraints: prices must be correct within 10 seconds of an update; we can't add more DB replicas this quarter; serving a slightly stale page for a few seconds is acceptable except for price.
</problem>
