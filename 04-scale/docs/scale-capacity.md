# Capacity Planning Worksheet

Example workload:

```text
10M customers
1 decision/day
20x peak factor
```

Expected:

```text
average ≈ 116 decisions/sec
peak    ≈ 2,315 decisions/sec
```

Before production sizing, measure:

- GECX requests/sec per worker
- p50/p95/p99 decision latency
- vector search QPS
- cache hit rate
- LLM tokens/request
- LLM provider rate limits
- queue wait time
- Databricks partition throughput
- Synapse write throughput
- retry percentage
- cost per accepted recommendation

Capacity should be derived from measured service limits, not from instance counts
chosen in an architecture diagram.
