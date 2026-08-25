# Stage 02 — Hardened Agentic RAG

[← 01 — Next-Best-Offer PoC](../01-next-best-offer/) &nbsp;·&nbsp; [portfolio index](../README.md) &nbsp;·&nbsp; next: [03 — System Engineering →](../03-system-engineering/) &nbsp;/&nbsp; [05 — Production Azure →](../05-production-azure/)

This stage takes the Stage 1 demo and adds the engineering layers a senior reviewer
would expect, without turning a small portfolio project into an infrastructure
project. It's written up as **[`PR.md`](PR.md)** — an actual reviewable pull request
against Stage 1, complete with a hiring-signal coverage table, design rationale, a
reviewer checklist, and an explicit "intentionally not included" section.

Two independent lines of work fork from here: [Stage 3](../03-system-engineering/)
hardens this service into a real distributed system, and
[Stage 5](../05-production-azure/) wires it into an enterprise Azure data platform.

## What's new since Stage 01

| Hiring signal | Implementation |
|---|---|
| RAG — chunking | `app/rag/chunker.py` |
| RAG — embedding | Gemini embedding adapter + deterministic test fallback |
| RAG — reranking | lexical + semantic score fusion |
| RAG — hybrid retrieval | BM25-like lexical score + vector cosine, top-k with metadata |
| Agentic — tool use | explicit typed tools (`app/tools.py`) |
| Agentic — working memory | bounded state object (`app/state.py`) |
| Agentic — state machine | PLAN → RETRIEVE → REASON → VALIDATE → RESPOND |
| Agentic — orchestration | `RecommendationOrchestrator` (`app/orchestrator.py`) |
| Prompt engineering | versioned structured prompt + context packing (`app/prompts.py`) |
| Observability | structured logging, spans, latency/token metrics (`app/observability.py`) |
| LLM tooling | HTTP client adapter + Gemini SDK adapter behind a protocol, so tests never need a live key |

Full rationale, the reviewer checklist, and what was deliberately left out (no Kafka,
no Kubernetes, no distributed tracing backend, no real vector database — infrastructure
that would add cost without adding hiring signal at this stage) is in **[`PR.md`](PR.md)**.

## Architecture

```mermaid
graph TD
    A[Customer Profile] --> B[Eligibility Rules]
    B --> C[RAG Retriever<br/>chunk → embed → hybrid search → rerank]
    C --> D[Orchestrator<br/>PLAN → RETRIEVE → REASON → VALIDATE → RESPOND]
    D --> E[Gemini Agent<br/>typed tools · versioned prompt]
    E --> F["/recommend<br/>structured, validated response"]
    D -.-> G[Observability<br/>request IDs · spans · latency/token metrics]
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# add GEMINI_API_KEY
uvicorn app.main:app --reload
```

## Tests

```bash
pytest -q
```

**9 tests, all passing** — API, orchestrator, prompt validation, and RAG regression
tests, none requiring a live API key (`app/fakes.py` provides a deterministic
in-process substitute for the Gemini client).
