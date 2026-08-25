# Stage 03 — System Engineering

[← 02 — Hardened Agentic RAG](../02-hardened-agentic-rag/) &nbsp;·&nbsp; [portfolio index](../README.md) &nbsp;·&nbsp; next: [04 — Scale Engineering →](../04-scale-engineering/)

After a (fictional) failed production deployment, the Stage 2 service is reviewed as a
**distributed system** rather than an isolated AI application, and wired into a real
enterprise Azure data platform for the first time.

## What's new since Stage 02

**Distributed-systems hardening** (`app/contracts.py`, `app/idempotency.py`):

- versioned data contracts between services
- deterministic recommendation idempotency (no duplicate offers on retry)
- failure-domain analysis and end-to-end correlation IDs
- SLO definitions and disaster-recovery runbooks (`docs/disaster-recovery.md`)
- explicit AI decision versioning

**Azure data platform integration** (`azure/`):

```mermaid
graph LR
    ADF[Azure Data Factory] --> ADLS[ADLS Gen2]
    ADLS --> DBX[Databricks<br/>bronze → silver → gold]
    DBX --> SYN[Synapse]
    DBX --> API[GECX API]
    SYN --> CRM[CRM / Analytics]
```

ADF owns orchestration and dependencies; Databricks owns transformation and feature
generation (bronze → silver → gold); Synapse exposes curated recommendation data. The
GECX service itself keeps sole responsibility for retrieval, agentic reasoning, and
final recommendation validation — the data platform never makes a business decision.

See `docs/system-engineering-review.md` for the full review and `docs/production-runbook.md`
/ `docs/disaster-recovery.md` for the operational side.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

The `azure/` directory is architecture and pipeline scaffolding (ADF pipeline JSON,
Databricks notebooks, a Synapse schema) — it documents how the service plugs into a
data platform, not a provisioned Azure subscription.

## Tests

```bash
pytest -q
```

**13 tests, all passing**, including new coverage for data contracts and idempotency
behavior (`tests/test_contracts.py`, `tests/test_idempotency.py`).
