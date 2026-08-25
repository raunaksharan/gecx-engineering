from __future__ import annotations

import logging
import time
import uuid
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Iterator


logger = logging.getLogger("gecx")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)


@dataclass
class Metrics:
    """Small in-process metrics object.

    A real service would export these values to OpenTelemetry/Prometheus.
    Keeping the interface tiny lets the application code remain provider
    agnostic while still making latency and token accounting visible during
    local development.
    """

    latency_ms: dict[str, float] = field(default_factory=dict)
    prompt_tokens: int = 0
    output_tokens: int = 0


@contextmanager
def traced(stage: str, metrics: Metrics, request_id: str) -> Iterator[None]:
    """Record stage latency without leaking customer data into logs.

    During debugging, stage-level timings are often more useful than one
    total request time because they immediately tell us whether a regression
    came from retrieval, model latency, or application code.
    """

    started = time.perf_counter()
    try:
        yield
    finally:
        elapsed = (time.perf_counter() - started) * 1000
        metrics.latency_ms[stage] = round(elapsed, 2)
        logger.info(
            "request_id=%s stage=%s latency_ms=%.2f",
            request_id,
            stage,
            elapsed,
        )


def new_request_id() -> str:
    return uuid.uuid4().hex[:12]
