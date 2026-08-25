# Observability for Production AI: Seeing What the Model Actually Did

## Traditional monitoring is insufficient

CPU, memory, errors and latency remain necessary, but AI systems add another
layer of behavior.

Track:

- model version
- prompt version
- token usage
- retrieval latency
- retrieved-document references
- tool calls
- agent steps
- confidence
- groundedness
- cost
- policy decisions
- workflow state

## Correlation

Every execution should carry a stable workflow and execution identity:

```text
Workflow ID
   ↓
Agent Execution
   ↓
Tool Invocation
   ↓
Retrieval
   ↓
Policy Evaluation
   ↓
Decision
```

This makes an AI workflow explainable operationally even when several services
and providers participate.

## Privacy warning

Observability data may contain the same sensitive information as the AI system.
Tracing must therefore follow the same access, retention and minimization rules
as primary application data.

## Key metrics

- successful workflow rate
- p95 latency
- cost per completed workflow
- retrieval failures
- tool failure rate
- policy blocks
- evidence completeness
- human intervention rate
