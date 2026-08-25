from dataclasses import dataclass


@dataclass(frozen=True)
class AutonomyBudget:
    """Explicit limits on autonomous execution."""

    max_steps: int
    max_cost_usd: float
    requires_human_approval: bool = False


def requires_human_review(
    confidence: float,
    approval_required: bool,
    minimum_confidence: float = 0.95,
) -> bool:
    """Keep human intervention policy outside model-generated text."""

    return approval_required or confidence < minimum_confidence
