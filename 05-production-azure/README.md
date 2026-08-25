# Stage 05 — Production Azure

[← 02 — Hardened Agentic RAG](../02-hardened-agentic-rag/) &nbsp;·&nbsp; [portfolio index](../README.md) &nbsp;·&nbsp; next: [06 — Microsoft-Native Rebuild →](../06-microsoft-native-rebuild/)

A sibling branch off Stage 2, not a continuation of Stages 3–4. Where Stage 3 hardened
the *service*, this stage asks a different question: what does it take to plug the
Stage 2 service into a real enterprise Azure data platform end-to-end?

## What's new since Stage 02

```mermaid
graph LR
    ADF[Azure Data Factory] --> ADLS[ADLS Gen2]
    ADLS --> DBX[Databricks<br/>bronze → silver → gold]
    DBX --> API[GECX API<br/>Stage 2 service, unmodified]
    DBX --> SYN[Synapse]
    SYN --> CRM[CRM / Analytics]
```

ADF owns orchestration and dependencies. Databricks owns transformation and feature
generation. Synapse exposes curated recommendation data for downstream consumers. The
GECX service (`app/`) is the same hardened agentic RAG service from Stage 2 — this
stage is entirely about what surrounds it.

## The honest part: `docs/production-review.md`

This is the artifact worth reading. It's a green-light review that states plainly what
moved from request-centric to data-centric, and then lists — without pretending any of
it is done — everything still required before this could actually go to production:
Managed Identity instead of static credentials, Key Vault, private endpoints, PII
masking, RBAC, retry/dead-letter strategy, rate limiting, an offline RAG evaluation
set, a model/prompt version registry, and more.

That list is the point. A staff engineer's production review names the gaps instead of
hiding them.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

`azure/` is architecture and pipeline scaffolding — ADF pipeline definitions,
Databricks notebooks, a Synapse schema — documenting the integration, not a
provisioned subscription.

## Tests

```bash
pytest -q
```

**9 tests, all passing** — the same suite as Stage 2, since the service code is
unchanged here; the new work is entirely in `azure/` and `docs/`.
