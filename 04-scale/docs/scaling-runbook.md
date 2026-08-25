# Scaling Runbook

## Queue depth rising

1. Check provider latency and rate limits.
2. Check worker saturation.
3. Increase workers only if the downstream dependency can absorb the traffic.
4. Otherwise apply admission control and let backlog drain.

## GECX latency rising

Check, in order:

1. cache hit rate
2. feature-store latency
3. retrieval latency
4. reranker latency
5. model-provider latency
6. concurrency limits

Do not immediately add LLM workers. The bottleneck may be upstream or downstream.

## Batch driver memory rising

Check for accidental `collect()`, large joins, unbounded group operations, or
single-partition skew.

The driver should coordinate Spark work, not become the data-processing engine.

## Cost rising faster than customers

Inspect:

- LLM calls/customer
- tokens/customer
- retrieval fan-out
- candidate count
- duplicate retries
- cache hit rate

The first scaling lever is often reducing work, not adding compute.
