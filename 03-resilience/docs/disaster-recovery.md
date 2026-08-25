# Disaster Recovery and Controlled Degradation

## Scenario: Databricks unavailable

Do not start scoring from partially refreshed data.

1. Mark the feature partition stale.
2. Stop downstream scoring.
3. Alert the pipeline owner.
4. Resume from the last successful partition.
5. Reconcile row counts before publishing.

## Scenario: GECX unavailable

1. Apply bounded retries with exponential backoff.
2. Persist the request/recommendation work item.
3. Use a deterministic fallback only where business policy allows it.
4. Replay failed requests after service recovery.

## Scenario: Synapse unavailable

GECX results should not be lost merely because analytical publication is unavailable.

Persist the validated recommendation and replay the publication step after recovery.

## Scenario: Bad product catalogue

Catalogue data is versioned. If a new version causes validation or business-rule
regressions, roll back to the last validated version.

## Recovery principle

Every important operation should be:

- retryable
- idempotent
- observable
- replayable
- reconcilable
