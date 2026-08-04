# ADR-0001: Instinct is the sole customer-facing product name

**Status:** accepted (2026-08) · **Decider:** Matt

## Decision
Instinct is the only top-level product name. Product areas use plain-language names (Diagnostic,
Company Model, People, Systems, Priorities, Agents, Workrooms, Governance, Memory, Home).
Historical project names never appear in the interface.

## Context
Six repos and five product concepts grew independently, each with its own brand (Call Module,
Company Brain, Pedigree, Signet, Personasmith, Buzz…). Preserving them would force users to learn
the history of the build instead of the product. Even the founder was losing track of which name
mapped to which function.

## Consequences
- The Component Register carries the old-name lookup; archive docs keep original vocabulary.
- Engineering may keep internal service names that never reach the UI.
- A distinctive name is only reintroduced if an asset earns a standalone identity (own buyer,
  community, or protocol) — the bar set in the naming architecture (archived).
