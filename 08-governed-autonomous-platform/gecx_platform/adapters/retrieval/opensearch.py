from gecx_platform.contracts.retrieval import RetrievedDocument


class OpenSearchRetriever:
    """Search-first adapter for clients with an existing OpenSearch estate."""

    def search(self, query: str, filters: dict, top_k: int) -> list[RetrievedDocument]:
        raise NotImplementedError("Connect OpenSearch here")
