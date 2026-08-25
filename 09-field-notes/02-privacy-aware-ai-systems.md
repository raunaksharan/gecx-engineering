# Designing Privacy-Aware AI Systems in the Cloud

## Thesis

Privacy cannot be bolted onto an AI system after the model is deployed. It must
follow data through its entire lifecycle.

```text
Data → Classification → Access → Minimization → Transformation
     → Training → Inference → Logging → Retention / Deletion
```

## Common leakage paths

AI systems can expose sensitive information through:

- prompts
- model inputs
- tracing platforms
- application logs
- vector stores
- notebooks
- debugging exports
- evaluation datasets
- cached responses

The model can be secure while the observability layer is not.

## Design controls

Use encryption in transit and at rest, strong identity and access controls,
private networking where appropriate, data minimization, tenant isolation,
retention policies, deletion workflows and auditable access.

For RAG systems, explicitly control which documents a tenant can retrieve.
Vector similarity is not an authorization mechanism.

## Production checklist

- Classify sensitive data before ingestion.
- Minimize what reaches models.
- Keep secrets outside prompts and code.
- Apply tenant-aware authorization before retrieval.
- Treat logs and traces as potentially sensitive data.
- Define retention and deletion behavior.
- Validate cloud and model-provider data handling against the client's
  contractual and regulatory requirements.
