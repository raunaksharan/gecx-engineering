from gecx_platform.control_plane.autonomy import requires_human_review
from gecx_platform.control_plane.coordinator import AgentResult, GECXCoordinator
from gecx_platform.control_plane.evidence import EvidenceLedger
from gecx_platform.control_plane.models import ActionContext
from gecx_platform.control_plane.policy import AutonomyPolicy, PolicyEngine, PolicyDenied
from gecx_platform.control_plane.state_machine import (
    InvalidTransition,
    Workflow,
    WorkflowState,
    transition,
)


def policy() -> AutonomyPolicy:
    return AutonomyPolicy(
        agent_id="decision-agent",
        allowed_reads=frozenset({"customer_context"}),
        allowed_writes=frozenset({"recommendation_draft"}),
        allowed_actions=frozenset({"generate_recommendation"}),
        max_steps=8,
        max_cost_usd=0.20,
    )


def context() -> ActionContext:
    return ActionContext(
        workflow_id="WF-1",
        execution_id="EX-1",
        agent_id="decision-agent",
        purpose="card_offer",
        actor="gecx",
        policy_version="P-1",
        model_version="M-1",
        prompt_version="PROMPT-1",
    )


def test_invalid_state_transition_is_blocked():
    workflow = Workflow("WF-1")

    try:
        transition(workflow, WorkflowState.EXECUTED)
    except InvalidTransition:
        pass
    else:
        raise AssertionError("workflow bypassed required control stages")


def test_coordinator_records_evidence():
    ledger = EvidenceLedger()
    coordinator = GECXCoordinator(PolicyEngine(), ledger)
    workflow = Workflow("WF-1")

    coordinator.execute_step(
        workflow,
        context(),
        policy(),
        AgentResult(
            action="generate_recommendation",
            result="approved_candidate",
            input_hash="in",
            output_hash="out",
        ),
        WorkflowState.DATA_VALIDATED,
    )

    assert workflow.state == WorkflowState.DATA_VALIDATED
    assert ledger.count() == 1
    assert list(ledger.by_workflow("WF-1"))[0].action == "generate_recommendation"


def test_policy_prevents_unauthorized_action():
    try:
        PolicyEngine().authorize(policy(), "execute_customer_offer")
    except PolicyDenied:
        pass
    else:
        raise AssertionError("unauthorized action was accepted")


def test_low_confidence_requires_review():
    assert requires_human_review(0.70, False) is True
    assert requires_human_review(0.99, False) is False
    assert requires_human_review(0.99, True) is True
