# ADR-002: Retrieval Engine Selection

Candidates:

- Pinecone
- Weaviate
- pgvector
- AlloyDB
- OpenSearch

## Evaluation dimensions

- corpus size
- query volume
- filtering
- hybrid search
- latency
- operational ownership
- existing client infrastructure
- cloud alignment
- backup/recovery
- cost

## Rule

Prefer an existing client platform when it satisfies the retrieval requirements
without creating unacceptable scale or operational risk.
