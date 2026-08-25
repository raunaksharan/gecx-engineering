from gecx_platform.contracts.agent import AgentRequest, AgentResponse


class ClaudeAgentRuntime:
    """Claude Agent SDK adapter.

    Claude-specific tool and session behavior stays inside this adapter. The
    rest of GECX sees the same AgentRuntime contract as every other provider.
    """

    def run(self, request: AgentRequest) -> AgentResponse:
        raise NotImplementedError("Connect Claude Agent SDK here")
