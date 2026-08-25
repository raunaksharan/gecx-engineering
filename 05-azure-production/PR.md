# PR: Wire the Stage 2 service into a production Azure data platform

## Summary

This PR doesn't touch `app/` at all — the Stage 2 hardened agentic RAG service ships
unmodified. The change is entirely about what surrounds it: an end-to-end Azure data
platform integration and an honest production-readiness review.

### Coverage added

| Hiring signal | Implementation |
|---|---|
| Pipeline orchestration | `azure/adf/pipelines/` — six ordered ADF pipelines, ingest through publish |
| Medallion transformation | `azure/databricks/{bronze,silver,gold}/` |
| Curated serving layer | `azure/synapse/schema.sql` |
| Architecture documentation | `azure/architecture.md`, `azure/README.md` |
| Production green-light review | `docs/production-review.md` |

## Design decisions

The service stays request-centric at its boundary (`/recommend`), but the data feeding
it becomes data-centric: enterprise systems continuously produce curated customer
signals upstream, rather than the service reaching out and assembling context itself
on every call.

## Reviewer checklist

- [x] ADF pipeline ordering documented and dependency-correct
- [x] bronze/silver/gold responsibilities kept separate
- [x] Synapse schema reviewed for the CRM/analytics consumption pattern
- [x] GECX service boundary unchanged — retrieval, reasoning, and validation still
      happen only inside the service
- [x] production-review.md lists every remaining control honestly

## Intentionally not included — see `docs/production-review.md`

Managed Identity, Key Vault, private endpoints, PII masking, RBAC, ADF retry/dead-letter
strategy, Databricks cluster policy, Synapse workload management, rate limiting,
OpenTelemetry export, a model/prompt version registry, an offline RAG evaluation set,
and a recommendation-to-conversion feedback loop are all named as the next production
controls, not implemented here. Naming them is the point of this review.
