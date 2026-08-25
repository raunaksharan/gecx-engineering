# MLOps: Automating Testing, Deployment and Integration for Production AI

## Thesis

MLOps is software delivery adapted to systems where code, data, models and
evaluation all change.

```text
Git Push
  ↓
Unit Tests
  ↓
Data Tests
  ↓
Feature Tests
  ↓
Model Evaluation
  ↓
Security Scan
  ↓
Integration Tests
  ↓
Registry
  ↓
Staging
  ↓
Canary
  ↓
Production
  ↓
Monitoring
```

## Testing layers

### Code

Unit, static analysis and dependency checks.

### Data

Schema, freshness, nulls, distributions and integrity.

### Features

Transformation correctness and training/serving consistency.

### Models

Accuracy, calibration, robustness, fairness where applicable and regression
against the production baseline.

### GenAI

Prompt regression, retrieval quality, groundedness, tool-use accuracy,
safety, latency and token cost.

## Deployment

Prefer automated promotion with explicit gates. Canary releases and rollback
paths are safer than replacing a production model in place.

The goal is not maximum automation. It is repeatable automation with visible
failure boundaries.
