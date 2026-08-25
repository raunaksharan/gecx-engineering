from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from .models import Customer, Product, Recommendation


class AgentStage(str, Enum):
    PLAN = "plan"
    RETRIEVE = "retrieve"
    REASON = "reason"
    VALIDATE = "validate"
    RESPOND = "respond"


@dataclass
class AgentState:
    """Bounded working memory for one recommendation request.

    Keeping state explicit makes the orchestration inspectable. If a future
    implementation needs another tool call, we add a field and a transition
    rather than hiding mutable state inside an agent framework.
    """

    customer: Customer
    stage: AgentStage = AgentStage.PLAN
    retrieved_products: list[Product] = field(default_factory=list)
    recommendation: Recommendation | None = None
    errors: list[str] = field(default_factory=list)
