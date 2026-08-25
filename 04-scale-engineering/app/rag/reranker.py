from __future__ import annotations

import math
from collections import Counter


def lexical_score(query: str, document: str) -> float:
    """Small BM25-like lexical signal.

    This is deliberately approximate. The point is to demonstrate hybrid
    retrieval mechanics without adding a search-server dependency to a tiny
    portfolio repository.
    """

    query_terms = Counter(query.lower().split())
    doc_terms = Counter(document.lower().split())

    if not query_terms:
        return 0.0

    matched = sum(min(count, doc_terms[term]) for term, count in query_terms.items())
    return matched / math.sqrt(sum(query_terms.values()) * max(sum(doc_terms.values()), 1))


def hybrid_score(semantic: float, lexical: float, semantic_weight: float = 0.7) -> float:
    return semantic_weight * semantic + (1 - semantic_weight) * lexical
