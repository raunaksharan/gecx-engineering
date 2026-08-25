# Azure Production Integration

This layer shows how the GECX decision engine plugs into a broader Azure data platform.

The flow is:

ADF -> ADLS Gen2 -> Databricks -> Synapse -> GECX API -> CRM / analytics

ADF owns orchestration and dependencies. Databricks owns transformation and feature
generation. Synapse exposes curated recommendation data. GECX remains responsible
for retrieval, agentic reasoning, and final recommendation validation.

These are architecture/deployment scaffolds, not claims that a real Azure subscription
has been provisioned.
