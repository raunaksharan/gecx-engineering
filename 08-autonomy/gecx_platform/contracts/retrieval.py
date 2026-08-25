from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class RetrievedDocument:
    document_id: str
    text: str
    score: float
    metadata: dict


class Retriever(Protocol):
    """Stable retrieval contract shared by supported vector/search engines."""

    def search(
        self,
        query: str,
        filters: dict,
        top_k: int,
    ) -> list[RetrievedDocument]:
        ...
