class ComplianceAgent:
    """Compliance capability.

    The agent can evaluate policy and block a workflow. It cannot execute a
    customer-facing decision or mutate the policy definitions it evaluates.
    """

    capabilities = frozenset({
        "evaluate_policy",
        "request_evidence",
        "block_workflow",
    })
