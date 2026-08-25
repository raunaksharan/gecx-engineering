# Stage 07 — Multi-Stack Platform

[← 04 — Scale Engineering](../04-scale-engineering/) &nbsp;·&nbsp; [portfolio index](../README.md) &nbsp;·&nbsp; next: [08 — Governed Autonomous Platform →](../08-governed-autonomous-platform/)

**This is the convergence stage.** It reunites the two branches that forked from
Stage 2 — [system engineering](../03-system-engineering/) (contracts, idempotency,
the Azure data platform) and [scale engineering](../04-scale-engineering/) (batch,
capacity, scaling runbooks) — into one codebase, then generalizes it so it isn't
locked to one agent framework or one vector database.

## Why converge instead of just picking one branch

Two teams hardening the same service in parallel is realistic — and so is the moment
an organization realizes both efforts need to ship together. Reconciling them here
(rather than discarding one) is itself the demonstrated skill: the merged `app/`
carries every module from both lines (`contracts.py`, `idempotency.py` from Stage 3;
`batch.py`, `scale.py` from Stage 4) with a single passing test suite, not two.

## What's new beyond the merge: provider-neutral adapters

```mermaid
graph TD
    Core[GECX Core<br/>business rules · orchestration · evidence]
    Core --> AR[AgentRuntime contract]
    Core --> RC[Retriever contract]
    AR --> LG[LangGraph]
    AR --> CAS[Claude Agent SDK]
    AR --> GADK[Google ADK]
    RC --> PC[Pinecone]
    RC --> WV[Weaviate]
    RC --> PGV[pgvector]
    RC --> ALD[AlloyDB]
    RC --> OS[OpenSearch]
```

Technology differences live in `gecx_platform/adapters/`. Business semantics stay in
GECX core and never import a specific vendor SDK directly. Each client deployment
picks a certified combination via `gecx_platform/profiles/client_profiles.yaml` and a
certification tier (`gecx_platform/certification-matrix.md`) instead of forking the
codebase per customer. The two ADRs in `gecx_platform/adr/` record why the boundary is
drawn where it is.

> Note: the on-disk package is named `gecx_platform/`, not `platform/` — Python's
> standard library already owns `platform`, and shadowing it silently breaks imports.
> (`docs/enterprise-platform-operating-model.md` and `docs/framework-evaluation-scorecard.md`
> still refer to it as "the platform layer" in prose, which is correct — the code
> package just needed a different name than the stdlib module.)

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## Tests

```bash
pytest -q
```

**18 tests, all passing** — the full merged suite from Stages 3 and 4
(`test_contracts`, `test_idempotency`, `test_batch`, `test_scale`, …) plus new
adapter-boundary tests (`tests/test_contract_boundaries.py`).
