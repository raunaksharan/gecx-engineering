from gecx_platform.contracts.retrieval import RetrievedDocument


class WeaviateRetriever:
    """Hybrid/semantic retrieval adapter."""

    def search(self, query: str, filters: dict, top_k: int) -> list[RetrievedDocument]:
        raise NotImplementedError("Connect Weaviate here")
