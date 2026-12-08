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
{problem}
</problem>
