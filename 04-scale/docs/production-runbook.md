# Production Runbook

## First 10 minutes

1. Identify the failed pipeline/service.
2. Capture ADF run ID, Databricks job ID and GECX request ID.
3. Check data freshness.
4. Check schema/contract failures.
5. Check GECX latency/error rate.
6. Check model provider status.
7. Check Synapse publication lag.
8. Determine whether the incident is data, platform, application, or dependency failure.

## Do not

- manually edit production data to make a pipeline pass;
- rerun an entire historical load without checking idempotency;
- bypass validation to restore throughput;
- change the prompt and model simultaneously during an incident.

## Incident evidence

Every incident should preserve:

- deployment version
- pipeline version
- feature version
- model version
- prompt version
- retrieval version
- affected partition/customer cohort
- error and latency metrics
- recovery action

The goal is not only to restore service. It is to make the failure reproducible.
