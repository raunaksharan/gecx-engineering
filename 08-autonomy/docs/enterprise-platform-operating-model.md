# Enterprise Platform Operating Model

## Product engineering

Owns the GECX core:

- business contracts
- evaluation framework
- policy engine
- versioning
- observability contracts
- security baseline

## Platform engineering

Owns adapters and certified integrations:

- agent runtimes
- retrieval engines
- model providers
- deployment modules
- compatibility tests

## Architecture

Owns client-specific technology selection.

The architect maps requirements to a certified profile or initiates a formal
exception when no profile fits.

## Presales

Sells the business capability and outcome, not a specific framework.

## Consulting

Deploys the selected profile and owns integration, testing, production rollout
and operational handover.

## Decision flow

```text
Business problem
      ↓
Client constraints
      ↓
Reference profile
      ↓
Architecture review
      ↓
ADR
      ↓
Certified implementation
      ↓
Production
```

## Non-negotiable boundary

Client-specific technology choices must not leak into the GECX business layer.

Adapters absorb infrastructure differences. The core remains stable.
