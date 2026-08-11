# 0017 — Framework Bench agents are analyst-class, not issued agents

Date: 2026-08-11 · Status: accepted

## Context

The Framework Bench ([framework-bench.html](../explainers/framework-bench.html), Fig. 01·B)
personifies the fifteen frameworks as agents — each with a voice, tools, working documents,
and a chat line that runs against loaded evidence. Its first draft was titled "Agent
Roster." That name is taken: the **Agent Roster** is the inventory of governed agents the
Agent Builder has issued — notary-signed manifests, scoped capabilities, attestations.
Calling frameworks "agents" invites the question an auditor will eventually ask: *who
signed these fifteen?*

## Decision

Two agent classes, kept deliberately distinct:

- **Issued agents** (the Agent Roster): act on the world through scoped capabilities.
  Every one exists because a notary signed its manifest ([ADR-0011](0011-notary-authority-is-client-side.md));
  their work is RACI-routed, gated, and attested. The governance spine applies in full.
- **Analyst agents** (the Framework Bench; the Strategist is the same class): product-
  internal. They read the workspace's own evidence and write draft analysis. No external
  capabilities, no consequential action, nothing to scope — so no notary signature. Their
  outputs enter the model as *unverified* Fact Records with provenance and earn `current`
  the same way any claim does: verification.

The surface is named **the Framework Bench**; "Agent Roster" stays reserved for issued
agents.

## Consequences

- The bench's final stage (RACI) terminates in a visible handoff to the Agent Builder —
  analysis ends where issuance begins; the two classes meet exactly there, and the
  constraint-to-intervention path (ToC picks *what*, RACI picks *who and how*, the Builder
  grants *with what powers*) stays intact.
- When the bench becomes a product surface, its agents' outputs must land through the
  `assert()` path as unverified claims (source: "client evidence via {agent}") — no second
  truth beside the company model.
- The audit story gains a clean sentence: analyst agents hold no powers, issued agents
  hold only signed ones.
