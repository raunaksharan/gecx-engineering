# Pull Request: Multi-Stack Enterprise Platform

## Summary

Introduce a provider-neutral GECX platform boundary so enterprise clients can use
different agent frameworks and retrieval engines without changing business logic.

## Added

- AgentRuntime contract
- Retriever contract
- LangGraph adapter
- Claude Agent SDK adapter
- Google ADK adapter
- Pinecone adapter
- Weaviate adapter
- pgvector adapter
- AlloyDB adapter
- OpenSearch adapter
- client architecture profiles
- certification tiers
- architecture decision records
- evaluation scorecard

## Design intent

The platform should scale across enterprise environments without turning every
customer deployment into a fork.

Technology differences belong in adapters and deployment profiles.

Business semantics belong in the GECX core.

## Validation

Python source is syntax-checked. Provider adapters are intentionally explicit
integration points rather than pretending to be connected to live vendor accounts.
