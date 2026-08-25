# Stage 06 — Microsoft-Native Rebuild

[← 04 — Scale Engineering](../04-scale-engineering/) &nbsp;·&nbsp; [portfolio index](../README.md) &nbsp;·&nbsp; next: [07 — Multi-Stack Platform →](../07-multi-stack-platform/)

A standalone architecture exercise — no `app/`, no running service, no pytest suite
beyond the control-plane sketch below. It exists to answer one question on paper
before writing production code: *what changes if GECX has to go all-in on Microsoft's
enterprise stack?* (Fictional framing: a post-acquisition reconstruction.)

## Principle

Microsoft provides enterprise cloud primitives; GECX retains workflow, governed
autonomy, evidence, and business semantics. The two should not blur together.

## Layers

```mermaid
graph TD
    A[Enterprise Apps] --> B[API Management + Entra]
    B --> C[GECX Control Plane]
    C --> D[Microsoft AI]
    D --> E[Fabric / ADLS / Databricks / Azure ML]
    E --> F[Azure Infrastructure]
```

## Contents

- reference architecture and service mapping (`docs/reference-architecture.md`, `docs/service-mapping.md`)
- migration plan and runbook (`docs/migration-plan.md`, `docs/migration-runbook.md`)
- identity/security model (`docs/identity-security.md`)
- data/AI architecture and MLOps (`docs/data-ai-architecture.md`, `docs/mlops.md`)
- observability and multi-tenancy (`docs/observability.md`, `docs/multitenancy.md`)
- four architecture decision records (`docs/adr/`)
- Azure infrastructure skeleton in Bicep (`infra/bicep/main.bicep`)
- a CI/CD pipeline skeleton (`pipelines/ci.yml`)
- ten post-acquisition engineering articles, rewritten for a Microsoft-native
  audience (`articles/`)
- the **first sketch** of a governed control plane (`gecx_platform/control_plane/`) —
  the idea Stage 8 later builds out fully

## Why this stage has almost no code

Because the point of it isn't code. A staff-level architecture pivot starts with
service mapping, ADRs, and a migration plan — the artifacts that let an organization
decide whether the rebuild is worth doing *before* anyone commits to an implementation.
The two files that do exist (`gecx_platform/control_plane/models.py` and `policy.py`)
are the minimum needed to prove the control-plane concept type-checks and is testable,
nothing more.

## Tests

```bash
pip install pytest
pytest -q
```

**2 tests, all passing** — `tests/test_control_plane.py` exercises the policy engine
sketch that Stage 8 later expands into a full authorization + evidence system.
