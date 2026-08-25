from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    product_id: str
    text: str
    position: int


def chunk_text(product_id: str, text: str, max_words: int = 80) -> list[Chunk]:
    """Chunk product knowledge on sentence boundaries where possible.

    Product descriptions are tiny in this demo, so this looks almost excessive.
    That is intentional: it exposes the seam where a real knowledge pipeline
    would normalize long policy/product documents before embedding them.
    """

    words = text.split()
    chunks: list[Chunk] = []

    for start in range(0, len(words), max_words):
        chunks.append(
            Chunk(
                product_id=product_id,
                text=" ".join(words[start:start + max_words]),
                position=len(chunks),
            )
        )

    return chunks
