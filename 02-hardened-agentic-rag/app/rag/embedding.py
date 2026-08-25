from __future__ import annotations

import hashlib
import math
from typing import Protocol


class Embedder(Protocol):
    async def embed(self, texts: list[str]) -> list[list[float]]: ...


class HashEmbedder:
    """Deterministic local embedding substitute for tests.

    This is not pretending to be a semantic embedding model. It simply gives
    the retrieval code a stable vector representation so regression tests can
    exercise cosine similarity without a network call or API key.
    """

    dimensions = 128

    async def embed(self, texts: list[str]) -> list[list[float]]:
        vectors = []

        for text in texts:
            vector = [0.0] * self.dimensions

            for token in text.lower().split():
                digest = hashlib.sha256(token.encode()).digest()
                index = int.from_bytes(digest[:4], "big") % self.dimensions
                vector[index] += 1.0

            norm = math.sqrt(sum(value * value for value in vector)) or 1.0
            vectors.append([value / norm for value in vector])

        return vectors


def cosine_similarity(left: list[float], right: list[float]) -> float:
    return sum(a * b for a, b in zip(left, right))
