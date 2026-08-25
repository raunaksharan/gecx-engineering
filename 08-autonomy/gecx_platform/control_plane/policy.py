from dataclasses import dataclass


@dataclass(frozen=True)
class AutonomyPolicy:
    agent_id: str
    allowed_reads: frozenset[str]
    allowed_writes: frozenset[str]
    allowed_actions: frozenset[str]
    max_steps: int
    max_cost_usd: float
    approval_required_for: frozenset[str] = frozenset()


class PolicyDenied(PermissionError):
    pass


class PolicyEngine:
    """Central authority for agent permissions.

    Agents can propose work, but they cannot expand their own permissions.
    Keeping authorization outside the agent runtime prevents prompt-level
    reasoning from silently becoming an enterprise security decision.
    """

    def authorize(
        self,
        policy: AutonomyPolicy,
        action: str,
        estimated_cost_usd: float = 0.0,
    ) -> None:
        if action not in policy.allowed_actions:
            raise PolicyDenied(f"Action '{action}' is not allowed")

        if estimated_cost_usd > policy.max_cost_usd:
            raise PolicyDenied("Autonomy budget exceeded")
