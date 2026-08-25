# Reference Autonomous Workflow

```text
REQUESTED
    |
    v
DATA_VALIDATED
    |
    v
ELIGIBILITY_CHECKED
    |
    v
COMPLIANCE_REVIEW
    |
    v
DECISION_GENERATED
    |
    v
DECISION_VALIDATED
    |
    v
APPROVED
    |
    v
EXECUTED
```

At every transition:

```text
agent proposes action
        ↓
policy authorizes action
        ↓
capability executes
        ↓
evidence is recorded
        ↓
state transition occurs
```

This sequence is deliberately boring.

That is a feature. Enterprise autonomy needs predictable orchestration more
than it needs a large number of autonomous personalities.
