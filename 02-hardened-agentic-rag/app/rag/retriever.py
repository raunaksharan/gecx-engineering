from __future__ import annotations

import asyncio

from ..models import Customer, Product
from .chunker import chunk_text
from .embedding import Embedder, cosine_similarity
from .reranker import hybrid_score, lexical_score


class ProductRetriever:
    """Hybrid product retriever.

    Retrieval happens before generation. This keeps context bounded and makes
    the evidence path independently testable. The semantic and lexical scores
    are combined only at ranking time, so either component can later be swapped
    for a real vector database or search engine.
    """

    def __init__(self, products: list[Product], embedder: Embedder) -> None:
        self.products = products
        self.embedder = embedder
        self._chunks = [
            chunk
            for product in products
            for chunk in chunk_text(product.id, product.description)
        ]
        self._vectors: list[list[float]] | None = None

    async def _ensure_index(self) -> None:
        if self._vectors is None:
            self._vectors = await self.embedder.embed(
                [chunk.text for chunk in self._chunks]
            )

    def retrieve(self, customer: Customer, top_k: int = 3) -> list[Product]:
        """Synchronous public boundary for the small API process.

        The embedding index is built once during startup in the real service.
        This fallback builds lazily so unit tests can instantiate the retriever
        without another application lifecycle dependency.
        """

        asyncio.run(self._ensure_index())

        query = (
            f"income {customer.annual_income} balance {customer.average_balance} "
            f"card spend {customer.monthly_card_spend} international spend "
            f"{customer.international_spend}"
        )

        # Numeric signals are not naturally semantic text, so we add the
        # customer's observable commercial context to the lexical query. The
        # deterministic eligibility layer remains the source of truth for hard
        # constraints.
        eligible_ids = {
            product.id
            for product in self.products
            if product.id not in customer.products
        }

        candidates = []
        query_vector = asyncio.run(self.embedder.embed([query]))[0]

        for index, chunk in enumerate(self._chunks):
            if chunk.product_id not in eligible_ids:
                continue

            semantic = cosine_similarity(query_vector, self._vectors[index])
            lexical = lexical_score(query, chunk.text)
            score = hybrid_score(semantic, lexical)
            candidates.append((score, chunk.product_id))

        candidates.sort(reverse=True)

        product_by_id = {product.id: product for product in self.products}
        seen: set[str] = set()
        result: list[Product] = []

        for _, product_id in candidates:
            if product_id in seen:
                continue
            seen.add(product_id)
            result.append(product_by_id[product_id])
            if len(result) >= top_k:
                break

        return result
