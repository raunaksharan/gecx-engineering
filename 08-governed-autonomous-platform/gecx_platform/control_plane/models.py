from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class ActionContext:
    """Immutable execution envelope carried through every autonomous action.

    The point is not ceremony. Once autonomous work crosses multiple systems,
    a stable identity is what lets operations reconstruct causality later.
    """

    workflow_id: str
    execution_id: str
    agent_id: str
    purpose: str
    actor: str
    policy_version: str
    model_version: str
    prompt_version: str
    input_refs: tuple[str, ...] = ()
    parent_execution_id: str | None = None
    timestamp: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


@dataclass(frozen=True)
class EvidenceRecord:
    """Append-only evidence describing one autonomous action."""

    context: ActionContext
    action: str
    tool: str | None
    input_hash: str
    output_hash: str
    result: str
    metadata: dict[str, Any] = field(default_factory=dict)
