# GECX Microsoft-Native Reference Architecture

```text
Enterprise Apps
      |
API Management + Entra ID
      |
GECX Control Plane
(workflow / policy / evidence / autonomy / approval)
      |
Microsoft AI Platform
(Azure AI / Foundry / Azure OpenAI / Azure AI Search / Azure ML)
      |
Microsoft Data Platform
(Fabric / ADLS / Azure Databricks / Azure SQL / Events)
      |
Azure Infrastructure
(AKS / Container Apps / GPU / VNets / Key Vault / Monitor)
```

GECX owns business workflow, policy, evidence, autonomy and decision semantics.
Microsoft services provide identity, compute, data, models, retrieval, networking and observability.
