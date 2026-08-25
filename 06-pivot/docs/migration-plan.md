# Post-Acquisition Migration Plan

## Phase 0: Inventory
Catalog services, models, prompts, vector stores, databases, pipelines, identities, secrets, integrations, SLOs and data-residency requirements.

## Phase 1: Azure landing zone
Establish subscriptions, networking, private connectivity, Entra identities, Key Vault, logging, policy and cost controls.

## Phase 2: Data
Move durable data first. Reconcile schemas, counts, freshness and business-level outputs.

## Phase 3: AI
Move model endpoints, embeddings, retrieval, evaluation, prompt assets, registries and observability. Run old/new systems in parallel.

## Phase 4: Workflows
Move GECX workflows behind Microsoft-native infrastructure while preserving workflow IDs and policy semantics.

## Phase 5: Cutover
Use canary tenants, traffic splitting, rollback gates and customer validation.

## Phase 6: Decommission
Remove legacy infrastructure only after audit retention, performance, acceptance and rollback criteria are satisfied.
