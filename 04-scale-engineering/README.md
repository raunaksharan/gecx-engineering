# Stage 04 — Scale Engineering

[← 03 — System Engineering](../03-system-engineering/) &nbsp;·&nbsp; [portfolio index](../README.md) &nbsp;·&nbsp; next: [07 — Multi-Stack Platform →](../07-multi-stack-platform/)

Stage 3 asked "is this a sound distributed system?" This stage asks the next
question: **what breaks at 100x the original workload?**

## What's new since Stage 03

`app/batch.py` and `app/scale.py` add:

- capacity modeling and bounded batching
- distributed batch boundaries and incremental-processing principles
- hot-path / cold-path separation
- backpressure and graceful degradation
- independent scaling domains
- an LLM work-reduction funnel — most of a batch never needs to reach the model at all

```mermaid
graph TD
    A[Incoming Batch] --> B{Eligibility Rules<br/>cheap, no LLM}
    B -->|ineligible: majority| Z[Filtered out]
    B -->|eligible: minority| C[Bounded Batch Windows]
    C --> D[Hot Path<br/>online /recommend]
    C --> E[Cold Path<br/>async batch scoring]
    D --> F[Gemini Agent]
    E --> F
    F --> G[Idempotent, versioned recommendations]
```

The funnel matters more than the infrastructure: eligibility rules run first and are
nearly free, so the expensive model call only ever sees the customers who could
plausibly qualify. Scale-specific runbooks and capacity math live in
`docs/scale-capacity.md`, `docs/scale-review.md`, and `docs/scaling-runbook.md`.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## Tests

```bash
pytest -q
```

**16 tests, all passing**, including new batch and scale-path coverage
(`tests/test_batch.py`, `tests/test_scale.py`) on top of everything inherited from
Stage 3.

This is the last stage before the branch reunites: [Stage 7](../07-multi-stack-platform/)
merges this scale-engineering line back with Stage 3's system-engineering line into one
platform.
