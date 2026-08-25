from dataclasses import dataclass, field
from datetime import datetime, timezone

@dataclass(frozen=True)
class ActionContext:
    # This identity follows a workflow across Azure services so operations can
    # reconstruct causality instead of joining unrelated provider logs.
    workflow_id: str
    execution_id: str
    agent_id: str
    tenant_id: str
    policy_version: str
    model_version: str
    prompt_version: str
    parent_execution_id: str | None = None
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
