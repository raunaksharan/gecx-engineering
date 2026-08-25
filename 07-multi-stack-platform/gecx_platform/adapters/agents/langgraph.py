from gecx_platform.contracts.agent import AgentRequest, AgentResponse


class LangGraphRuntime:
    """LangGraph adapter.

    The real implementation would own graph construction, checkpoints and tool
    orchestration here. Keeping it behind the GECX interface prevents LangGraph
    types from leaking into business logic.
    """

    def run(self, request: AgentRequest) -> AgentResponse:
        raise NotImplementedError("Connect LangGraph runtime here")
