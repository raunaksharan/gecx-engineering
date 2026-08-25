from gecx_platform.contracts.agent import AgentRequest, AgentResponse


class GoogleADKRuntime:
    """Google ADK adapter for GCP-native client profiles."""

    def run(self, request: AgentRequest) -> AgentResponse:
        raise NotImplementedError("Connect Google ADK here")
