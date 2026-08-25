# Production Green-Light Review

The project has moved from a standalone AI proof-of-concept toward a platform-aware
service.

The original application was request-centric: a customer arrived at the API and
the agent generated a recommendation.

The production architecture is data-centric: enterprise systems continuously produce
curated customer signals, the recommendation engine consumes those signals, and the
decisions are published for operational and analytical use.

## Remaining controls before real production

- Managed Identity rather than static credentials
- Key Vault for secrets
- private endpoints / network isolation
- PII classification and masking
- RBAC and least privilege
- ADF retry and dead-letter strategy
- Databricks job sizing and cluster policy
- Synapse workload management
- API rate limiting and batch APIs
- OpenTelemetry export
- model and prompt version registry
- offline RAG evaluation set
- recommendation-to-conversion feedback loop
- data retention/deletion controls

These are documented as next production controls rather than faked in a portfolio repo.
