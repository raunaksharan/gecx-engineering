# Microsoft Data and AI Architecture

```text
Enterprise Sources
 -> Fabric / Data Factory
 -> ADLS / Fabric Lakehouse
 -> Validation + Transformation
 -> Curated Data
 -> Feature Engineering
 -> Azure ML / Training
 -> Model Registry
 -> Azure AI / Foundry
 -> Azure AI Search / RAG
 -> GECX Decision Workflow
```

Keep raw data appropriately immutable, schemas contractual, features versioned, lineage explicit, and offline/online transformations consistent.

Do not force Fabric and Databricks into one answer. Use Databricks where Spark, ML engineering or existing investment materially justify it.
