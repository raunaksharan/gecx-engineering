# Stage 01 — Next-Best-Offer PoC

[← portfolio index](../README.md) &nbsp;·&nbsp; next: [02 — Hardened Agentic RAG →](../02-hardened-agentic-rag/)

A deliberately small GenAI proof-of-concept for bank sales. This is the seed every
later stage in this repository builds on, forks from, or converges back into.

The system takes a synthetic customer profile, applies deterministic banking-product
eligibility rules, retrieves the small set of relevant products, and asks Gemini to
rank the eligible products and generate a concise relationship-manager recommendation.

The important design choice: the model is **not** responsible for hard eligibility
decisions. Those are handled in Python. The model is used where probabilistic
reasoning is useful — ranking, explaining the recommendation, and drafting the
outreach message.

## Architecture

```mermaid
graph LR
    A[Customer Profile] --> B[Eligibility Rules]
    B --> C[Product Retrieval]
    C --> D[Gemini Recommendation Agent]
    D --> E["/recommend<br/>next_best_offer · confidence · reasons · sales_message"]
```

## Why this is intentionally small

This is a portfolio-sized implementation, not a production banking platform. There is
no real customer data, no CRM integration, and no attempt to model credit risk.

The engineering signal is in the boundaries:

- deterministic business rules stay outside the LLM
- retrieval is isolated from model orchestration
- the LLM returns a validated Pydantic object
- the API layer doesn't know how Gemini works
- tests exercise the rules without requiring an API key

That keeps the demo easy to understand while still resembling the shape of a real
enterprise AI service — the shape every later stage hardens, scales, or governs.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# add GEMINI_API_KEY
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/docs`.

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

## Tests

```bash
pytest -q
```

**5 tests, all passing** — API contract tests plus rule-engine unit tests. No live API
key required (`tests/conftest.py` sets a placeholder so settings validation passes at
import time; `app/repository.py` and the rule engine never touch a real network call).
