from dataclasses import dataclass
from enum import Enum


class WorkflowState(str, Enum):
    REQUESTED = "REQUESTED"
    DATA_VALIDATED = "DATA_VALIDATED"
    ELIGIBILITY_CHECKED = "ELIGIBILITY_CHECKED"
    COMPLIANCE_REVIEW = "COMPLIANCE_REVIEW"
    DECISION_GENERATED = "DECISION_GENERATED"
    DECISION_VALIDATED = "DECISION_VALIDATED"
    APPROVED = "APPROVED"
    EXECUTED = "EXECUTED"
    BLOCKED = "BLOCKED"
    FAILED = "FAILED"


@dataclass
class Workflow:
    workflow_id: str
    state: WorkflowState = WorkflowState.REQUESTED


class InvalidTransition(ValueError):
    pass


_ALLOWED = {
    WorkflowState.REQUESTED: {WorkflowState.DATA_VALIDATED, WorkflowState.BLOCKED},
    WorkflowState.DATA_VALIDATED: {WorkflowState.ELIGIBILITY_CHECKED, WorkflowState.BLOCKED},
    WorkflowState.ELIGIBILITY_CHECKED: {WorkflowState.COMPLIANCE_REVIEW, WorkflowState.BLOCKED},
    WorkflowState.COMPLIANCE_REVIEW: {
        WorkflowState.DECISION_GENERATED,
        WorkflowState.BLOCKED,
    },
    WorkflowState.DECISION_GENERATED: {
        WorkflowState.DECISION_VALIDATED,
        WorkflowState.BLOCKED,
    },
    WorkflowState.DECISION_VALIDATED: {
        WorkflowState.APPROVED,
        WorkflowState.BLOCKED,
    },
    WorkflowState.APPROVED: {WorkflowState.EXECUTED},
}


def transition(workflow: Workflow, target: WorkflowState) -> Workflow:
    """Advance only through explicitly authorized business states."""

    if target not in _ALLOWED.get(workflow.state, set()):
        raise InvalidTransition(f"{workflow.state} -> {target} is not allowed")

    workflow.state = target
    return workflow
