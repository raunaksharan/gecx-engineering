# Identity and Security Model

```text
Agent
  -> GECX Policy
  -> Entra Identity
  -> RBAC / Resource Permissions
  -> Network Boundary
  -> Data Authorization
  -> Audit
```

Prefer managed identities and workload identities over long-lived secrets.

Agent permissions must be enforced by infrastructure, not prompts.

Tenant identity must follow the request through GECX, retrieval, data, model and action layers.

Vector similarity is never an authorization mechanism.
