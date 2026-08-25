from gecx_platform.contracts.retrieval import RetrievedDocument


class AlloyDBRetriever:
    """Google Cloud / PostgreSQL-compatible retrieval adapter."""

    def search(self, query: str, filters: dict, top_k: int) -> list[RetrievedDocument]:
        raise NotImplementedError("Connect AlloyDB here")
