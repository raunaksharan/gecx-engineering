from dataclasses import dataclass

class PolicyDenied(PermissionError):
    pass

@dataclass(frozen=True)
class AutonomyPolicy:
    agent_id: str
    allowed_actions: frozenset[str]
    max_steps: int
    max_cost_usd: float

class PolicyEngine:
    # Model reasoning can propose an action. Authorization stays outside the
    # model and can be reinforced by Entra and Azure resource permissions.
    def authorize(self, policy: AutonomyPolicy, action: str, estimated_cost_usd: float = 0.0) -> None:
        if action not in policy.allowed_actions:
            raise PolicyDenied(f"Action '{action}' is not permitted")
        if estimated_cost_usd > policy.max_cost_usd:
            raise PolicyDenied("Autonomy budget exceeded")
