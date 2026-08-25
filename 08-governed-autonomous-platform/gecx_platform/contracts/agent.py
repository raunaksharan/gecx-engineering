from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class AgentRequest:
    """Business-level request shared by all agent runtimes."""

    customer_id: str
    task: str
    context: dict


@dataclass(frozen=True)
class AgentResponse:
    """Stable response contract exposed above framework-specific adapters."""

    recommendation: str
    confidence: float
    trace_id: str


class AgentRuntime(Protocol):
    """Adapter boundary for agent frameworks.

    Framework-specific state machines, tool execution and SDK behavior stay
    below this interface. The GECX decision layer should not import a framework
    directly.
    """

    def run(self, request: AgentRequest) -> AgentResponse:
        ...
