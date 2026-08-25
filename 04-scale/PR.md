# PR: Scale GECX for 100x the original workload

## Summary

Stage 3 asked whether the system was structurally sound. This PR asks what breaks when
volume goes up two orders of magnitude, and adds the batch and scaling layer to answer
it.

### Coverage added

| Hiring signal | Implementation |
|---|---|
| Capacity modeling | `docs/scale-capacity.md` |
| Bounded batching | `app/batch.py` |
| Distributed batch boundaries | `app/batch.py` |
| Hot-path / cold-path separation | `app/scale.py` |
| Backpressure & graceful degradation | `app/scale.py` |
| Independent scaling domains | `docs/scale-review.md` |
| LLM work-reduction funnel | eligibility rules run before any model call, filtering the majority of a batch for free |
| Scaling runbook | `docs/scaling-runbook.md` |

## Design decisions

The instinct to "add more infrastructure" is deliberately resisted. Instead, the
funnel is inverted: cheap deterministic rules run first and eliminate most of a batch
before it ever reaches the model, so the expensive path only ever sees customers who
could plausibly qualify. Scaling the LLM path second is cheaper than scaling it first.

Hot (online `/recommend`) and cold (async batch scoring) paths are kept independently
scalable so a batch spike can't degrade online latency.

## Reviewer checklist

- [x] capacity model with stated assumptions
- [x] batch boundaries are bounded, not unbounded queues
- [x] hot/cold path isolation
- [x] backpressure behavior defined
- [x] graceful degradation defined
- [x] scaling runbook for on-call
- [x] tests for batch and scale paths (`tests/test_batch.py`, `tests/test_scale.py`)

## Intentionally not included

No message broker, no autoscaling infrastructure-as-code, no load-test results against
real traffic. This is the capacity *model* and the code boundaries it implies — Stage 7
is where this line of work reunites with system engineering into one platform.
