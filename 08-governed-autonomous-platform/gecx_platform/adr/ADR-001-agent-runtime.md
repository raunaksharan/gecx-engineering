# ADR-001: Agent Runtime Selection

## Decision

Select the agent runtime based on client workload and platform constraints.

Candidates:

- LangGraph
- Claude Agent SDK
- Google ADK

## Evaluation dimensions

- workflow/state management
- tool orchestration
- human approval
- streaming
- observability
- deployment model
- model/provider portability
- operational maturity
- client cloud alignment

## Rule

No framework is globally designated as the universal GECX runtime.

The selected runtime must be recorded in a client-specific architecture decision
record and conform to the common AgentRuntime contract.
