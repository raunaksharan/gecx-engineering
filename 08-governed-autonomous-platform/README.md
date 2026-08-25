# Stage 08 — Governed Autonomous Platform

[← 07 — Multi-Stack Platform](../07-multi-stack-platform/) &nbsp;·&nbsp; [portfolio index](../README.md) &nbsp;·&nbsp; next: [09 — Engineering Articles →](../09-engineering-articles/)

**The capstone.** Everything from Stage 7 (the converged, provider-neutral platform)
plus the control plane [Stage 6](../06-microsoft-native-rebuild/) only sketched on
paper — now fully built out and generalized beyond Azure.

## The problem this solves

Give three specialist agents (data, compliance, decision) the ability to act
autonomously, and one of them will eventually become the de facto system of record for
a business process nobody designed it to own. This stage prevents that with a control
plane that sits *above* the agents rather than trusting any one of them to self-govern.

```mermaid
graph TD
    DA[Data Agent] --> COORD[Coordinator]
    CA[Compliance Agent] --> COORD
    DEC[Decision Agent] --> COORD
    COORD --> POL{Policy Engine<br/>authorize?}
    POL -->|denied| DENY[PolicyDenied]
    POL -->|allowed, within budget| CAP[Capability executes]
    CAP --> EV[Append-only Evidence Ledger]
    EV --> SM[Workflow State Machine advances]
    SM -.human escalation on ambiguous state.-> HR[Human review]
```

## What's new since Stage 07

`gecx_platform/control_plane/` (`autonomy.py`, `coordinator.py`, `evidence.py`,
`state_machine.py`, plus the `models.py`/`policy.py` inherited and expanded from
Stage 6):

- **immutable action context** — every agent action carries a frozen, auditable record
- **workflow state machine** — invalid transitions are rejected, not silently allowed
- **centralized policy authorization** — agents propose, the policy engine decides
- **autonomy budgets** — bounded blast radius per agent per workflow
- **append-only evidence ledger** — the audit trail an agent can't rewrite
- **human-review escalation** — an explicit helper for the cases policy won't auto-decide

`gecx_platform/agents/` gives each specialist a narrow capability boundary
(`compliance_agent.py`, `data_agent.py`, `decision_agent.py`) — none of them can reach
outside their lane, by construction, not by convention.

Design principle, from **[`PR.md`](PR.md)**: agents are specialists, the coordinator
owns the workflow, policy owns authorization, the evidence ledger owns the audit trail.
No single agent framework gets to become the system of record by accident.
`docs/autonomous-systems-governance.md` and `docs/autonomy-operating-model.md` cover
the full model; `docs/client-autonomy-profile.yaml` shows how a client's autonomy
budget is actually configured.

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

**22 tests, all passing** — the full Stage 7 suite plus `tests/test_control_plane.py`,
covering invalid state transitions, evidence recording, unauthorized actions, and
human escalation.

---

This is the top of the code stack. [Stage 9](../09-engineering-articles/) writes up the
platform for an external audience; [Stage 10](../10-enterprise-playbooks/) covers how
it would actually be sold and delivered.
