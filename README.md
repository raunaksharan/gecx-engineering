# GECX

Combined index of the 10 project folders in this repo. Each `##` section below is a
folder; its content is copied from that folder's own `README.md` (or, where a folder's
README repeats material already shown under an earlier folder, only what's new to it),
so nothing here is invented — it's the same text, deduplicated and put in one place.

## Table of contents

- [01-genesis](#01-genesis)
- [02-hardening](#02-hardening)
- [03-resilience](#03-resilience)
- [04-scale](#04-scale)
- [05-azure-production](#05-azure-production)
- [06-pivot](#06-pivot)
- [07-convergence](#07-convergence)
- [08-autonomy](#08-autonomy)
- [09-field-notes](#09-field-notes)
- [10-playbooks](#10-playbooks)

---

## 01-genesis

*(from `01-genesis/README.md`)*

# GECX — Banking Next-Best-Offer

A deliberately small GenAI proof-of-concept for bank sales.

The system takes a synthetic customer profile, applies deterministic banking-product eligibility rules, retrieves the small set of relevant products, and asks Gemini to rank the eligible products and generate a concise relationship-manager recommendation.

The important design choice is that the model is **not** responsible for hard eligibility decisions. Those are handled in Python. The model is used where probabilistic reasoning is useful: ranking, explaining the recommendation, and drafting the outreach message.

### Architecture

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

### Run locally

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

### Why this is intentionally small

This is a portfolio-sized implementation rather than a production banking platform. There is no real customer data, no CRM integration, and no attempt to model credit risk.

The useful engineering signal is in the boundaries:

- deterministic business rules stay outside the LLM;
- retrieval is isolated from model orchestration;
- the LLM returns a validated Pydantic object;
- the API layer does not know how Gemini works;
- tests exercise the rules without requiring an API key.

That keeps the demo easy to understand while still resembling the shape of a real enterprise AI service.

[↑ back to top](#table-of-contents)

---

## 02-hardening

`02-hardening/README.md` carries the same core text shown under [01-genesis](#01-genesis)
above — the app itself is described the same way. What this stage actually adds over
Stage 1 (RAG chunking/embedding/reranking, an agent state machine, typed tools,
observability) is written up in `02-hardening/PR.md`, not the README.

[↑ back to top](#table-of-contents)

---

## 03-resilience

*(the sections of `03-resilience/README.md` not already shown above)*

### Production Azure integration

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

### Systems engineering hardening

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

[↑ back to top](#table-of-contents)

---

## 04-scale

*(the section of `04-scale/README.md` not already shown above — it also contains the
"Production Azure integration" and "Systems engineering hardening" sections from
[03-resilience](#03-resilience), identically)*

### Scale engineering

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

[↑ back to top](#table-of-contents)

---

## 05-azure-production

`05-azure-production/README.md` contains the base description from
[01-genesis](#01-genesis) plus the "Production Azure integration" section from
[03-resilience](#03-resilience), identically — no additional unique text beyond those.

[↑ back to top](#table-of-contents)

---

## 06-pivot

*(from `06-pivot/README.md`, in full — this stage's README doesn't overlap with any other)*

# GECX Microsoft-Native Rebuild

Post-acquisition reconstruction of GECX around Microsoft enterprise offerings.

### Principle
Microsoft provides enterprise cloud primitives; GECX retains workflow, governed autonomy, evidence, and business semantics.

### Layers
Enterprise Apps -> API Management + Entra -> GECX Control Plane -> Microsoft AI -> Fabric/ADLS/Databricks/Azure ML -> Azure Infrastructure

### Contents
- reference architecture
- service mapping
- migration plan
- identity/security model
- data/AI architecture
- MLOps
- observability
- multi-tenancy
- architecture decisions
- migration runbook
- Azure infrastructure skeleton
- CI/CD skeleton
- post-acquisition engineering articles
- control-plane example and tests

[↑ back to top](#table-of-contents)

---

## 07-convergence

*(the section of `07-convergence/README.md` not already shown above — it also contains
the base description, "Production Azure integration", "Systems engineering hardening",
and "Scale engineering" sections from the earlier folders, identically)*

### Multi-stack enterprise platform

GECX is now provider-neutral at the core. Enterprise client deployments select
certified agent and retrieval profiles through adapters and architecture decision
records.

Supported evaluation tracks include:

**Agent runtimes:** LangGraph, Claude Agent SDK, Google ADK.

**Retrieval:** Pinecone, Weaviate, pgvector, AlloyDB, OpenSearch.

See `platform/` and `docs/enterprise-platform-operating-model.md`.

[↑ back to top](#table-of-contents)

---

## 08-autonomy

*(the section of `08-autonomy/README.md` not already shown above — it contains every
prior section too: base description, Production Azure integration, Systems engineering
hardening, Scale engineering, and Multi-stack enterprise platform, identically)*

### Governed autonomous execution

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

[↑ back to top](#table-of-contents)

---

## 09-field-notes

*(from `09-field-notes/README.md`, in full)*

# GECX Engineering Articles

A technical publication series derived from the GECX enterprise AI platform.

### Series

1. Cloud AI Performance Engineering
2. Privacy-Aware AI Systems
3. Scalable AI/ML Architecture
4. End-to-End Data Lifecycle
5. Robust Data Pipelines
6. MLOps Automation
7. High-Performance AI Workloads
8. AI Observability
9. Multi-Tenant Enterprise AI
10. Unified Enterprise AI Reference Architecture

### Editorial principle

These are engineering articles, not product marketing.

Each article starts from an operational problem, explains the mechanism behind
it, shows the architecture, identifies tradeoffs and ends with practical
production controls.

The series deliberately treats AI as a systems discipline spanning:

data → software → models → infrastructure → operations → governance.

### Suggested publishing sequence

Publish articles 1–9 individually. Use article 10 as the synthesis piece that
ties the entire engineering philosophy together.

[↑ back to top](#table-of-contents)

---

## 10-playbooks

No README shipped with this folder in the original project. It contains four documents:

- `00-enterprise-operating-model.docx`
- `01-presales-playbook.docx`
- `02-architecture-playbook.docx`
- `03-consulting-delivery-playbook.docx`

[↑ back to top](#table-of-contents)
