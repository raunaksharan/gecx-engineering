# Agent and Retrieval Evaluation Scorecard

All candidates should be evaluated against identical workloads.

## Agent benchmark

1. simple tool use
2. multi-step investigation
3. stateful workflow
4. human approval
5. retry
6. timeout
7. parallel tool calls
8. structured output
9. failure recovery
10. trace completeness

## Retrieval benchmark

1. semantic search
2. metadata filtering
3. hybrid search
4. reranking
5. high-concurrency search
6. index rebuild
7. incremental updates
8. backup/restore
9. tenant isolation
10. cost under representative load

## Measurements

- p50/p95/p99 latency
- successful workflow rate
- retrieval recall@k
- groundedness
- failure recovery
- operational complexity
- cost
- observability coverage
- portability
- security/governance fit

A technology wins a client profile by satisfying the workload and constraints,
not by winning a generic benchmark.
