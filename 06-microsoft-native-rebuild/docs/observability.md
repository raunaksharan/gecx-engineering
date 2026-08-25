# Unified AI Observability

Every execution carries:

`workflow_id`, `execution_id`, `parent_execution_id`, `tenant_id`, `agent_id`, `model_version`, `prompt_version`, `policy_version`.

Trace:

```text
Workflow -> Agent -> Model -> Tool -> Retrieval -> Policy -> Decision -> Enterprise Action
```

Azure Monitor, Application Insights and Log Analytics provide infrastructure observability; GECX evidence provides business-level decision reconstruction.

Tracing is potentially sensitive data and must follow privacy controls.
