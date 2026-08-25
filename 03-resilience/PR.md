# PR: Harden GECX into a distributed system + wire in an Azure data platform

## Summary

Stage 2 hardened the *service*. This PR reviews it as a distributed system instead of
an isolated AI application, and connects it to a real enterprise data platform for the
first time.

### Coverage added

| Hiring signal | Implementation |
|---|---|
| Versioned data contracts | `app/contracts.py` |
| Idempotency | `app/idempotency.py` — no duplicate recommendations on retry |
| Failure-domain analysis | `docs/system-engineering-review.md` |
| End-to-end correlation IDs | threaded through `app/observability.py` |
| SLO definitions | `docs/system-engineering-review.md` |
| Disaster recovery | `docs/disaster-recovery.md` |
| Production runbook | `docs/production-runbook.md` |
| Explicit AI decision versioning | `app/contracts.py` |
| Data platform integration | `azure/adf/` (pipelines), `azure/databricks/` (bronze/silver/gold), `azure/synapse/schema.sql` |

## Design decisions

Idempotency is enforced at the recommendation layer, not assumed at the infrastructure
layer — a retried request must produce the same decision, not a new one.

The Azure integration is one-directional in responsibility: ADF and Databricks own
data movement and feature generation, Synapse exposes curated output, and the GECX
service keeps sole ownership of retrieval, agentic reasoning, and final validation. The
data platform never makes a business decision.

## Reviewer checklist

- [x] versioned contracts between services
- [x] idempotent recommendation writes
- [x] correlation IDs on every request
- [x] documented SLOs
- [x] disaster-recovery runbook
- [x] production runbook
- [x] data platform scaffolding reviewed for ownership boundaries
- [x] no business logic in ADF/Databricks/Synapse layer

## Intentionally not included

Managed Identity, Key Vault, private endpoints, and RBAC are called out as *next*
controls in `docs/production-review.md` rather than implemented here — see Stage 5.
This PR is about structural correctness, not a provisioned Azure subscription.
