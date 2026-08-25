from dataclasses import dataclass


@dataclass(frozen=True)
class CapacityPlan:
    """Small capacity model used to make scaling assumptions explicit.

    This deliberately stays separate from deployment configuration. Capacity
    assumptions should be testable and reviewable before someone converts them
    into autoscaling policies.
    """

    daily_decisions: int
    peak_multiplier: float = 20.0
    seconds_per_day: int = 86_400

    @property
    def average_rps(self) -> float:
        return self.daily_decisions / self.seconds_per_day

    @property
    def peak_rps(self) -> float:
        return self.average_rps * self.peak_multiplier


def funnel_size(
    population: int,
    eligibility_rate: float,
    propensity_rate: float,
    candidate_rate: float,
    llm_rate: float,
) -> dict[str, int]:
    """Model the principle that expensive reasoning happens last."""

    eligibility = int(population * eligibility_rate)
    propensity = int(eligibility * propensity_rate)
    candidates = int(propensity * candidate_rate)
    llm = int(candidates * llm_rate)

    return {
        "population": population,
        "eligible": eligibility,
        "propensity": propensity,
        "candidates": candidates,
        "llm": llm,
    }
