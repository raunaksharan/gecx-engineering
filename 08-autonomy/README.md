# GECX — Banking Next-Best-Offer

A deliberately small GenAI proof-of-concept for bank sales.

The system takes a synthetic customer profile, applies deterministic banking-product eligibility rules, retrieves the small set of relevant products, and asks Gemini to rank the eligible products and generate a concise relationship-manager recommendation.

The important design choice is that the model is **not** responsible for hard eligibility decisions. Those are handled in Python. The model is used where probabilistic reasoning is useful: ranking, explaining the recommendation, and drafting the outreach message.

## Architecture

```text
Customer Profile
      |
      v
Eligibility Rules
      |
      v
Product Retrieval
      |
      v
Gemini Recommendation Agent
      |
      +--> next_best_offer
      +--> confidence
      +--> reasons
      +--> sales_message
      |
      v
FastAPI /recommend
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# add GEMINI_API_KEY
uvicorn app.main:app --reload
```

Then open:

`http://127.0.0.1:8000/docs`

Example:

```bash
curl -X POST http://127.0.0.1:8000/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "C1001",
    "age": 34,
    "annual_income": 120000,
    "average_balance": 45000,
    "products": ["checking", "savings"],
    "monthly_card_spend": 5200,
    "international_spend": 1800
  }'
```

## Why this is intentionally small

This is a portfolio-sized implementation rather than a production banking platform. There is no real customer data, no CRM integration, and no attempt to model credit risk.

The useful engineering signal is in the boundaries:

- deterministic business rules stay outside the LLM;
- retrieval is isolated from model orchestration;
- the LLM returns a validated Pydantic object;
- the API layer does not know how Gemini works;
- tests exercise the rules without requiring an API key.

That keeps the demo easy to understand while still resembling the shape of a real enterprise AI service.


## Production Azure integration

```text
Azure Data Factory
        ↓
ADLS Gen2
        ↓
Databricks
 bronze → silver → gold
        ↓
customer features / offer candidates
        ↓
GECX API
        ↓
Synapse
        ↓
CRM / analytics
```

See `azure/` for the integration scaffolding and `docs/production-review.md`
for the remaining production controls.


## Systems engineering hardening

After a failed production deployment, the architecture was reviewed as a distributed
system rather than an isolated AI application.

The hardening layer adds:

- versioned data contracts
- deterministic recommendation idempotency
- batch/online workload separation
- failure-domain analysis
- replay/reconciliation principles
- end-to-end correlation IDs
- SLO definitions
- disaster recovery runbooks
- infrastructure-as-code delivery boundaries
- explicit AI decision versioning

See `docs/system-engineering-review.md`.


## Scale engineering

The next architecture review asks what breaks at 100x the original workload.

The scale layer adds:

- capacity modeling
- distributed batch boundaries
- bounded batching
- incremental processing principles
- hot-path / cold-path separation
- backpressure
- graceful degradation
- independent scaling domains
- LLM work reduction funnels
- scale-specific runbooks

See `docs/scale-review.md`.


## Multi-stack enterprise platform

GECX is now provider-neutral at the core. Enterprise client deployments select
certified agent and retrieval profiles through adapters and architecture decision
records.

Supported evaluation tracks include:

**Agent runtimes:** LangGraph, Claude Agent SDK, Google ADK.

**Retrieval:** Pinecone, Weaviate, pgvector, AlloyDB, OpenSearch.

See `platform/` and `docs/enterprise-platform-operating-model.md`.


## Governed autonomous execution

The latest layer adds a control plane for autonomous workflows:

```text
Agents propose
     ↓
Coordinator sequences
     ↓
Policy authorizes
     ↓
Capability executes
     ↓
Evidence records
     ↓
State advances
```

This allows data, compliance and decision capabilities to cooperate without
becoming independent workflow owners.

See `docs/autonomous-systems-governance.md`.
