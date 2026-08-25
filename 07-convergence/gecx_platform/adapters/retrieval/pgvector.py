from gecx_platform.contracts.retrieval import RetrievedDocument


class PgVectorRetriever:
    """PostgreSQL-native vector retrieval adapter."""

    def search(self, query: str, filters: dict, top_k: int) -> list[RetrievedDocument]:
        raise NotImplementedError("Connect pgvector here")
