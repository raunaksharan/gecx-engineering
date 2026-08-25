# GECX Systems Engineering Review

## Context

The production deployment failed after the AI service had already been integrated
with Azure Data Factory, Databricks and Synapse.

The review treats GECX as a distributed system rather than assuming that the
failure belongs to the LLM or application code.

The primary objective is to make the platform **observable, replayable, contract-driven,
and independently deployable**.

## Failure-domain model

```text
Source
  ↓
Ingestion
  ↓
Storage
  ↓
Transformation
  ↓
Feature contract
  ↓
Candidate generation
  ↓
GECX
  ↓
Recommendation validation
  ↓
Serving
  ↓
CRM / analytics
```

Each boundary needs an explicit success criterion, owner, telemetry and recovery
strategy.

## Data contracts

Enterprise data should cross system boundaries through versioned schemas.

The AI service must never silently accept a malformed feature record. A failed
contract should be quarantined and surfaced as a data-quality incident.

## Idempotency

Every recommendation receives a deterministic business/request identity derived
from customer, feature version, model version and recommendation date.

Retries must not create duplicate customer actions.

## Batch and online paths

Batch scoring and online recommendation are treated as separate workloads.

Batch prioritizes throughput, partitioning, retry and cost.

Online requests prioritize latency, concurrency, timeout and graceful degradation.

## Platform delivery

Infrastructure and deployment configuration belong in source control.

```text
GitHub
  ↓
CI
  ↓
unit + integration + RAG regression
  ↓
security / quality checks
  ↓
IaC
  ↓
DEV → STAGING → PROD
```

Production changes should be reproducible rather than manually configured.

## Observability

A common correlation identifier should connect:

- ADF run
- Databricks job
- data/feature version
- GECX request
- model version
- prompt version
- retrieval version
- Synapse publication

This turns a business question such as "why was customer C123 not contacted?"
into a traceable technical investigation.

## SLOs

Initial examples:

| Service | SLO |
|---|---|
| GECX availability | 99.9% |
| GECX p95 latency | < 2.5s |
| GECX p99 latency | < 5s |
| API 5xx rate | < 0.5% |
| Daily batch completion | before 06:00 |
| Data freshness | < 24h |
| Failed batch records | < 0.1% |

These should be validated against actual business requirements before becoming
formal production commitments.

## AI-specific versioning

Every recommendation should retain:

- model version
- prompt version
- embedding version
- retriever version
- product catalogue version
- feature version

Without this metadata, an observed change in conversion cannot be reliably
attributed to a specific system change.

## Recovery model

```text
Detect
  ↓
Isolate
  ↓
Retry
  ↓
Fallback
  ↓
Replay
  ↓
Reconcile
```

Examples:

- Databricks failure → restart failed partition.
- GECX timeout → bounded retry, then queue/fallback.
- Synapse outage → persist result and replay publication.
- Bad catalogue → roll back catalogue version.
- Upstream freshness failure → do not score against stale data unless policy permits it.

## Production review conclusion

The system should not be declared production-ready because each component works
individually. Production readiness depends on the contracts between components.

The review therefore prioritizes:

1. data contracts
2. idempotency
3. replayability
4. environment isolation
5. end-to-end tracing
6. SLOs
7. controlled degradation
8. versioned AI decisions
9. automated deployment
10. disaster recovery testing
