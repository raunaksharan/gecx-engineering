# GECX Scale Review

## Review question

The system is production-safe. The next question is whether the architecture still
works at 100x the original workload.

The answer is not to make the LLM faster. The system must make the LLM do less work.

## Capacity model

Example planning assumption:

```text
10M customers
× 1 recommendation/day
= 10M decisions/day

10M / 86,400
≈ 116 decisions/sec average
```

A 20x peak factor produces roughly:

```text
≈ 2,300 decisions/sec peak
```

This number becomes the starting point for capacity tests across API workers,
queues, feature stores, vector retrieval, model providers and downstream storage.

These are planning assumptions, not production commitments.

## Where the original design breaks

### 1. Driver-side collection

The Databricks prototype used `collect()` and serial HTTP calls. That is acceptable
for a tiny proof of concept but fails as the candidate set approaches millions.

The production pattern is:

```text
Spark partitions
    ↓
bounded batches
    ↓
distributed workers
    ↓
GECX batch API
    ↓
Delta result store
```

The Spark driver should never become the coordination bottleneck for the whole workload.

### 2. LLM fan-out

Do not send every customer and every product candidate to an LLM.

Use a funnel:

```text
10M customers
   ↓ eligibility
3M
   ↓ propensity
300K
   ↓ candidate ranking
30K
   ↓ retrieval
10K
   ↓ LLM reasoning
```

The expensive operation belongs at the end of the funnel.

### 3. Full refresh processing

Daily full recomputation becomes increasingly expensive.

Prefer change-driven processing:

```text
CDC
 ↓
changed transactions
 ↓
affected customers
 ↓
affected features
 ↓
affected candidates
 ↓
affected recommendations
```

### 4. Synchronous batch execution

Large workloads should use queues and asynchronous workers.

```text
scheduler
   ↓
queue
   ↓
workers
   ↓
GECX
   ↓
result store
```

Workers can scale independently and queue depth becomes a useful backpressure signal.

### 5. Retrieval scale

Do not run semantic search over the entire knowledge corpus when metadata can
reduce the search space first.

```text
all documents
 ↓ segment/product/region filters
candidate corpus
 ↓ vector search
top 100
 ↓ reranking
top 10
```

Cheap filtering should precede expensive semantic operations.

## Hot path / cold path

### Online

```text
request
 ↓
customer context cache
 ↓
candidate lookup
 ↓
GECX
 ↓
response
```

### Batch

```text
banking events
 ↓
ADF
 ↓
Databricks
 ↓
feature computation
 ↓
distributed scoring
 ↓
warehouse
```

The two paths have different SLOs and scaling characteristics and should not be
forced into one execution model.

## Backpressure

External dependencies have finite capacity.

The system therefore uses:

- bounded queues
- rate limiting
- bounded concurrency
- exponential backoff
- circuit breaking
- dead-letter handling

A burst should increase queue depth rather than immediately take down the dependency.

## Graceful degradation

The system should have explicit levels:

```text
1. Full RAG + LLM
2. RAG + deterministic ranking
3. Precomputed recommendation
4. Rules-based fallback
5. No recommendation
```

The failure of an AI dependency should not automatically become a failure of the
entire business workflow.

## Independent scaling domains

Avoid one deployment unit for everything.

```text
GECX platform
 ├── online decision service
 ├── retrieval service
 ├── batch workers
 └── evaluation workers
```

Each can scale according to its own bottleneck.

## Data architecture

A customer context store should expose a compact, prepared representation rather
than forcing every online request to reconstruct context from multiple analytical
tables.

This reduces latency and removes unnecessary database fan-out.

## Scale invariants

The following should remain true as volume increases:

1. One customer request does not require a full-table scan.
2. One retry does not create a duplicate business action.
3. One provider outage does not take down the entire recommendation workflow.
4. One large batch does not monopolize online capacity.
5. One malformed record does not poison an entire partition.
6. Adding workers increases throughput without changing business semantics.
7. Increasing customers does not require proportionally increasing LLM calls.

## Recommended architecture

```text
                         Clients
                            |
                       API Gateway
                            |
                 +----------v----------+
                 | GECX Online Service |
                 +----------+----------+
                            |
             +--------------+--------------+
             |              |              |
             v              v              v
        Context Store   Retrieval       Cache
                           |
                           v
                       Vector Index
                           |
                           v
                     Decision Engine
                      /           \
                     v             v
                  Rules           LLM
                     \             /
                      v           v
                     Recommendation
                           |
                    +------+------+
                    |             |
                   CRM         Synapse


                 ---- BATCH PLANE ----

Core Banking
     |
    ADF
     |
   ADLS
     |
 Databricks
     |
Incremental Features
     |
Candidate Generation
     |
Queue
     |
Distributed GECX Workers
     |
Result Store


                 ---- PLATFORM PLANE ----

Identity
Networking
Secrets
CI/CD
IaC
Observability
Rate limiting
Capacity management
Disaster recovery
```

## Final finding

Scale is achieved primarily by reducing expensive work, partitioning workloads,
and making each boundary independently scalable.

The LLM is a reasoning component. It should not become the system's distributed
database, ETL engine, scheduler, or primary filtering mechanism.
