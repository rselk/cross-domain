Cache stampede on our product catalog service.

We run ~40 stateless API servers behind a load balancer, serving ~25k requests/sec at peak. Product data lives in Postgres; a Redis cache in front holds rendered product pages with a 5-minute TTL. A cache miss costs ~120ms of DB work; a hit costs ~2ms.

When a popular key expires, hundreds of servers miss at the same instant and all hit Postgres for the same rows. DB CPU spikes, p99 latency jumps from 40ms to 3s, timeouts trigger client retries, which make it worse. Recovery takes 30-90 seconds. It happens a few times a day, usually after a price update invalidates a batch of hot keys at once.

Tried: random TTL jitter (helps a bit, not for bulk invalidations), a distributed lock per key (lock service becomes its own hotspot and adds latency on every miss), and request coalescing per server (doesn't help across 40 servers).

Constraints: prices must be correct within 10 seconds of an update; we can't add more DB replicas this quarter; serving a slightly stale page for a few seconds is acceptable except for price.
