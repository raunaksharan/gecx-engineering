# Pull Request: Governed Autonomous Coordination Layer

## Summary

Add a control plane above GECX's existing agent and retrieval abstractions.

The goal is to prevent autonomous workflows from fragmenting across data,
compliance and decision systems.

## Added

- immutable action context
- workflow state machine
- centralized policy authorization
- autonomy budgets
- append-only evidence ledger
- coordinator
- narrow data/compliance/decision capability boundaries
- human-review decision helper
- client autonomy profile
- governance and operating-model documentation
- control-plane tests

## Design principle

Agents are specialists.

The coordinator owns the workflow.

Policy owns authorization.

The evidence ledger owns the audit trail.

This prevents an agent framework from becoming the de facto system-of-record for
business process execution.

## Validation

Python source is syntax-checked and control-plane tests cover:

- invalid state transitions
- evidence recording
- unauthorized actions
- human escalation
