from collections.abc import Iterable, Iterator
from typing import TypeVar

T = TypeVar("T")


def bounded_batches(items: Iterable[T], size: int) -> Iterator[list[T]]:
    """Split work into bounded requests.

    The boundary is intentionally small and deterministic. Higher layers can
    combine it with a queue, async workers, retry policy and provider-specific
    rate limits without making the batching primitive aware of infrastructure.
    """

    if size <= 0:
        raise ValueError("batch size must be positive")

    batch: list[T] = []

    for item in items:
        batch.append(item)

        if len(batch) == size:
            yield batch
            batch = []

    if batch:
        yield batch
