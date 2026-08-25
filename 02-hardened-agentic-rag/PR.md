# PR: Harden GECX into a production-shaped AI retrieval service

## Summary

This PR takes the original banking next-best-offer demo and adds the engineering layers a senior reviewer would expect without turning a small portfolio project into an infrastructure project.

### Coverage added

| Hiring signal | Implementation |
|---|---|
| RAG — chunking | `app/rag/chunker.py` |
| RAG — embedding | Gemini embedding adapter + deterministic test fallback |
| RAG — reranking | lexical + semantic score fusion |
| RAG — retrieval | top-k retriever with metadata |
| RAG — hybrid search | lexical BM25-like score + vector cosine |
| Agentic — tool use | explicit typed tools |
| Agentic — working memory | bounded state object |
| Agentic — state machine | PLAN → RETRIEVE → REASON → VALIDATE → RESPOND |
| Agentic — orchestration | `RecommendationOrchestrator` |
| Prompt engineering | versioned structured prompt + context packing |
| Python engineering | dataclasses, protocols, async I/O, dependency boundaries |
| Testing | unit, API, RAG regression, prompt validation |
| Debugging | request IDs, stage timings, failure context |
| Observability | structured logging, spans, latency/token metrics |
| LLM tooling | HTTP client adapter + Gemini SDK adapter |

## Design decisions

The biggest change is not adding more code. It is moving responsibilities to the right boundaries.

The LLM still cannot decide hard product eligibility. Python rules do that first.

Retrieval also happens before generation. The model receives a bounded context packet instead of the entire product catalogue.

Every agent transition is explicit. This makes the system easier to debug than a single `agent.run()` call whose internal behavior is difficult to reason about.

The external model is behind a protocol, so tests do not require a live API key.

## Reviewer checklist

- [x] deterministic business rules before LLM
- [x] bounded retrieval context
- [x] typed tool contracts
- [x] explicit agent state machine
- [x] structured generation
- [x] async API path
- [x] regression tests for retrieval
- [x] prompt-level tests
- [x] request/stage logging
- [x] latency metrics
- [x] token metrics when provider supplies them
- [x] no customer PII in logs
- [x] provider calls isolated behind adapters

## Intentionally not included

This is still a portfolio project. There is no Kafka cluster, Kubernetes deployment, distributed tracing backend, real vector database, or production CRM connector.

Those would add infrastructure, not hiring signal, at this stage.
