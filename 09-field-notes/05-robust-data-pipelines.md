# Production Data Pipelines for AI: Ingestion, Transformation and Features

## Ingestion patterns

Support the workload rather than forcing every source into one mechanism:

- batch files
- APIs
- change-data capture
- streaming events
- database extracts

## Pipeline architecture

```text
Source
  ↓
Ingestion
  ↓
Validation
  ↓
Raw Storage
  ↓
Transform
  ↓
Curated Data
  ↓
Feature Engineering
  ↓
Feature Store / Training Tables
```

## Reliability requirements

Pipelines should be:

- idempotent
- observable
- retryable
- schema-aware
- versioned
- lineage-aware

A retry should not duplicate a business transaction.

A schema change should fail visibly rather than silently producing bad features.

## Feature engineering

Centralize reusable transformations where appropriate. Record feature
definitions, versions, owners and source dependencies.

For time-sensitive ML, enforce point-in-time correctness so the training set
does not accidentally include information that would not have existed when the
prediction was made.
