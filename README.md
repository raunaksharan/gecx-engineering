# GECX — an engineering portfolio in ten stages

<!--
  After pushing this repo to GitHub, replace the line below with a real badge:
  [![CI](https://github.com/<you>/<repo>/actions/workflows/ci.yml/badge.svg)](https://github.com/<you>/<repo>/actions/workflows/ci.yml)
-->

**GECX is a fictional bank.** Everything in this repository — the customer data, the
Azure subscription, the acquisition that triggers Stage 6 — is synthetic, built to give
a portfolio project a real business shape instead of ten disconnected toy scripts.

What's real: the code runs, the tests pass, and the engineering decisions are the ones
a staff-level engineer actually has to make — where to put the boundary between a demo
and a production system, when to harden versus when to ship, how to converge two
diverging branches of work back into one platform, and what changes when the same
problem has to serve more than one client.

## For the impatient reader

Ten stages, each a self-contained project, each building on real decisions made in the
stages before it:

| # | Stage | What it demonstrates | Tests |
|---|-------|----------------------|:-:|
| 01 | [Next-Best-Offer PoC](01-next-best-offer/) | Clean boundary between deterministic business rules and an LLM; the model never makes the eligibility decision | 5 ✅ |
| 02 | [Hardened Agentic RAG](02-hardened-agentic-rag/) | RAG (chunk/embed/rerank/hybrid retrieve), an explicit agent state machine, typed tools, structured generation, observability | 9 ✅ |
| 03 | [System Engineering](03-system-engineering/) | Idempotency, typed contracts, an Azure data platform behind the service (ADF → Databricks → Synapse), DR plan, production runbook | 13 ✅ |
| 04 | [Scale Engineering](04-scale-engineering/) | Batch processing, capacity planning, scaling runbooks — the "what breaks at 100x" pass | 16 ✅ |
| 05 | [Production Azure](05-production-azure/) | The Stage 2 service wired end-to-end into a real enterprise data platform; a green-light production review that's honest about what's still missing | 9 ✅ |
| 06 | [Microsoft-Native Rebuild](06-microsoft-native-rebuild/) | A post-acquisition architecture pivot: ADRs, migration plan/runbook, and the first sketch of a governed control plane | 2 ✅ |
| 07 | [Multi-Stack Platform](07-multi-stack-platform/) | **Convergence.** Merges the system-engineering and scale-engineering branches (03+04) and adds a vendor-neutral adapter layer (LangGraph / Claude Agent SDK / Google ADK, 5 retrieval backends) so the platform isn't locked to one framework | 18 ✅ |
| 08 | [Governed Autonomous Platform](08-governed-autonomous-platform/) | **Capstone.** Takes the Stage 6 control-plane sketch and turns it real: policy authorization, autonomy budgets, an append-only evidence ledger, a workflow state machine, and specialist agents that can't become the system of record by accident | 22 ✅ |
| 09 | [Engineering Articles](09-engineering-articles/) | A 10-part technical writing series pulled from the platform work — communication as an engineering skill | — |
| 10 | [Enterprise Playbooks](10-enterprise-playbooks/) | Operating model, presales, architecture, and delivery playbooks — the organizational scaffolding around the code, not just the code | — |

**94 automated tests, all passing**, verified in a clean environment as part of assembling
this repo (see [Verifying it yourself](#verifying-it-yourself)).

## Why this isn't a straight line

The obvious way to fake ten "incremental" projects is to bolt one feature onto the
last repo, ten times in a row. That produces a changelog, not an engineering story.
What actually happened here is closer to how staff-level work goes: two people take the
same hardened service in different directions, a business event forces an architecture
pivot, and eventually someone has to reconcile the branches into one platform.

```mermaid
graph TD
    S1["01 · Next-Best-Offer PoC<br/>FastAPI + Gemini + rules"]
    S2["02 · Hardened Agentic RAG<br/>retrieval, orchestrator, observability"]
    S3["03 · System Engineering<br/>Azure data platform, DR, runbooks"]
    S4["04 · Scale Engineering<br/>batch, capacity, scaling runbooks"]
    S5["05 · Production Azure<br/>ADF → Databricks → Synapse"]
    S6["06 · Microsoft-Native Rebuild<br/>architecture pivot + control-plane sketch"]
    S7["07 · Multi-Stack Platform<br/>converges 03+04, vendor-neutral adapters"]
    S8["08 · Governed Autonomous Platform<br/>converges 07 + control plane · capstone"]
    S9["09 · Engineering Articles"]
    S10["10 · Enterprise Playbooks"]

    S1 --> S2
    S2 --> S3
    S2 --> S5
    S3 --> S4
    S3 --> S7
    S4 --> S7
    S6 -.control-plane concept.-> S8
    S7 --> S8
    S8 --> S9
    S8 --> S10
```

Stage 2 forks twice: once into the system/scale-engineering line (03 → 04), once into
the Azure production-integration line (05). Stage 6 is a standalone architecture
exercise that doesn't touch the running service at all — it exists to answer "what
changes if the platform has to go all-in on Microsoft" and to prototype a governance
control plane on paper first. Stage 7 is where the fork gets reconciled: it merges 03
and 04 back together and generalizes the result so it isn't locked to one vendor's
agent framework or vector database. Stage 8 is the capstone: it takes the control-plane
idea Stage 6 only sketched and actually builds it — policy engine, evidence ledger,
autonomy budgets — on top of the converged platform from Stage 7.

## How to read this repository

If you're evaluating this for a hiring decision, the fastest path is:

1. **[Stage 1](01-next-best-offer/)** — 10 minutes. Confirms the basics are solid: clean
   FastAPI service, sane boundary between rules and model, tests that don't need a live
   API key.
2. **[Stage 2's PR.md](02-hardened-agentic-rag/PR.md)** — reads like a real pull request
   because it's written like one: a hiring-signal table, design rationale, a reviewer
   checklist, and an explicit "intentionally not included" section instead of pretending
   the demo is bigger than it is.
3. **[Stage 8](08-governed-autonomous-platform/)** — the ceiling. Read `PR.md` and
   `docs/autonomous-systems-governance.md` for how the governance layer actually works.
4. **[Stage 10](10-enterprise-playbooks/)** if you want to see the non-code side: how this
   work would actually be sold, architected, and delivered inside an organization.

Every code stage after Stage 1 ships a `PR.md` written as if a senior engineer were
reviewing the diff from the previous stage — summary, what was added, design decisions,
and what was deliberately left out.

## Tech stack

| Layer | Choices shown across the stages |
|---|---|
| API | FastAPI, Pydantic v2, pydantic-settings, async I/O |
| LLM / agentic | Gemini (google-genai), explicit state machines, typed tool contracts, versioned prompts |
| RAG | Custom chunker, embedding adapter, lexical+vector hybrid retrieval, reranking |
| Multi-framework adapters (Stage 7+) | LangGraph, Claude Agent SDK, Google ADK, Pinecone, Weaviate, pgvector, AlloyDB, OpenSearch |
| Data platform (Stage 3, 5+) | Azure Data Factory, Databricks (bronze/silver/gold), Synapse |
| Governance (Stage 8) | Policy engine, autonomy budgets, append-only evidence ledger, workflow state machine |
| Infra as code | Bicep (Stage 6), infra scaffolds per stage |
| Testing | pytest, pytest-asyncio, FastAPI TestClient, deterministic fakes for all LLM calls |
| CI | GitHub Actions — see [`.github/workflows/ci.yml`](.github/workflows/ci.yml) |

## Verifying it yourself

Every Python stage is independent and installs the same way:

```bash
cd 0N-stage-name
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

Tests never call a live model: `app/fakes.py` in each stage provides a deterministic
stand-in, and `tests/conftest.py` sets a placeholder API key purely so Pydantic settings
validation passes at import time. Nothing about that is hidden — it's the same pattern
you'd use to keep CI fast and offline-capable in a real service.

## What this repository is not

It is not a claim of having shipped this at a real bank. There is no real customer
data, no live Azure subscription, no production incident history. Every stage says so
explicitly. The thing being demonstrated is judgment: knowing where that line is, and
building right up to it without pretending to cross it.

---

Maintained by Raunak. Replace this line with a LinkedIn / portfolio link before publishing.
