class DecisionAgent:
    """Decision capability.

    This agent proposes recommendations. Execution remains outside its
    authority unless the coordinator explicitly grants that capability.
    """

    capabilities = frozenset({
        "rank_candidates",
        "generate_recommendation",
        "request_context",
    })
