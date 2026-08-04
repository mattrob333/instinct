# ADR-0003: Agent manifests are runtime-agnostic; runtimes get adapters

**Status:** accepted (2026-08) · **Decider:** Matt

## Decision
The unit Instinct produces is a complete, portable agent manifest (purpose, persona, instructions,
tools, scopes, prohibited actions, owner, approvers). Deployment is an **export adapter** per
runtime: Microsoft Copilot, Slack, Hermes Agent, Buzz-style workrooms, and whatever else a client
already runs. Instinct does not bet its architecture on any one runtime.

## Context
Buzz is a promising substrate for human+agent collaboration, but building the product on someone
else's runtime is a dependency we don't control. Clients also arrive with a runtime already chosen.
The durable asset is the governed definition of the agent, not the venue it runs in.

## Consequences
- The manifest schema is core IP and must stay adapter-friendly (no runtime-specific fields in core).
- Buzz becomes one adapter target — possibly the reference one — not the foundation.
- Governance (attestation, scopes) must be enforceable at manifest level even on runtimes with
  weak native controls; where a runtime can't enforce a control, the manifest states it and the
  approval record shows the human accepted that residual risk.
