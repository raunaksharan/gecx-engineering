from dataclasses import dataclass
from gecx_platform.control_plane.evidence import EvidenceLedger
from gecx_platform.control_plane.models import ActionContext, EvidenceRecord
from gecx_platform.control_plane.policy import AutonomyPolicy, PolicyEngine
from gecx_platform.control_plane.state_machine import Workflow, WorkflowState, transition


@dataclass(frozen=True)
class AgentResult:
    action: str
    result: str
    input_hash: str
    output_hash: str
    tool: str | None = None


class GECXCoordinator:
    """Coordinates autonomous capabilities under one controlled workflow.

    The coordinator deliberately owns state transitions, policy authorization
    and evidence recording. Individual agents remain specialists and cannot
    silently skip a compliance or validation stage.
    """

    def __init__(
        self,
        policy_engine: PolicyEngine,
        ledger: EvidenceLedger,
    ) -> None:
        self.policy_engine = policy_engine
        self.ledger = ledger

    def execute_step(
        self,
        workflow: Workflow,
        context: ActionContext,
        policy: AutonomyPolicy,
        result: AgentResult,
        next_state: WorkflowState,
    ) -> Workflow:
        self.policy_engine.authorize(
            policy=policy,
            action=result.action,
        )

        transition(workflow, next_state)

        self.ledger.record(
            EvidenceRecord(
                context=context,
                action=result.action,
                tool=result.tool,
                input_hash=result.input_hash,
                output_hash=result.output_hash,
                result=result.result,
            )
        )

        return workflow
