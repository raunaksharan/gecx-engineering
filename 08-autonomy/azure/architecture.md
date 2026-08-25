# Production Architecture

```text
Core banking / CRM / transactions
              |
              v
     Azure Data Factory
              |
              v
          ADLS Gen2
              |
              v
 Databricks: bronze -> silver -> gold
              |
              +--> customer features
              +--> offer candidates
              |
              v
          GECX API
       RAG + Agent
              |
              v
           Synapse
              |
       +------+------+
       |             |
      CRM         Analytics
```

### Responsibility boundaries

**ADF:** scheduling, dependencies, retries, parameterization.

**Databricks:** distributed transformation, customer 360, features, candidate
generation, batch evaluation.

**Synapse:** curated analytical serving and recommendation/outcome analysis.

**GECX:** hybrid retrieval, agent state, tool use, prompt construction, LLM
reasoning, and final validation.

The model receives curated evidence. It is not turned into an accidental ETL engine.
