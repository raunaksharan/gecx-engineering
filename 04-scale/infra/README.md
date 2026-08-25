# Infrastructure and Delivery

The production review recommends infrastructure-as-code and environment isolation.

```text
infra/
├── modules/
│   ├── storage/
│   ├── adf/
│   ├── databricks/
│   ├── synapse/
│   ├── networking/
│   └── monitoring/
└── environments/
    ├── dev/
    ├── staging/
    └── prod/
```

A real deployment would use Terraform or Bicep, Azure Managed Identity, Key Vault,
private endpoints, RBAC and policy-as-code.

The repository deliberately documents these controls instead of pretending that
fake resource IDs represent a live Azure subscription.
