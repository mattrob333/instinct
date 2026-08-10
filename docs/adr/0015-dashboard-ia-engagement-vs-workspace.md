# 0015 — Dashboard IA: the engagement is a funnel, the workspace is a place

Date: 2026-08-10 · Status: accepted

## Context

The clickable demo's left rail presented eleven stops as one flat journey. Walking the
user flow (advisor taking a client from intake to a retainer), Matt identified that the
rail conflates three different kinds of surface: the advisor's own portfolio view, a
per-prospect funnel that runs once and ends, and a per-client workspace that runs for
years. The essays make the same cut — "you ran the framework once" is the funnel;
"Instinct keeps it running" is the place.

## Decision

Three surfaces, named in the rail and (eventually) in the product's routing:

1. **The practice** — advisor Home. Portfolio of companies: stage, current constraint,
   signals, and what's waiting on the advisor (approval gates, upcoming reviews).
2. **The engagement** — per prospect, a staged funnel: Intake → Research Brief →
   Diagnostic Session → Constraint Reveal, ending at the **paid diagnostic** (the first
   deliverable). The engagement *creates* the workspace: the model captured on the
   diagnostic call seeds the client's workspace — no second discovery call.
3. **Company workspace** — per client, entered from Home: Company Model, Priorities,
   Agent Builder, Agent Roster, Audit Register, Weekly Review. This is what the retainer
   buys; the client sees a scoped view of the same place.

Sub-decisions settled with it:

- **The live Pulse is the retainer's headline.** A diagnostic-only buyer receives the
  static snapshot (model + constraint + priorities). The continuously-running view
  (living-system explainer, Fig. 02) belongs to the workspace and is what distinguishes
  paying for a report from paying for a running system.
- **Agent Builder: advisor's bench, with a client tier as upsell.** Default posture:
  the builder is advisor-side; clients see the Roster with capability boundaries and
  gates. The upsell (install posture): the client org's employees get the requester
  lens — they can go in and request agents — and the org appoints its **own notary**,
  a named person inside the company responsible for signing issuance. This is the
  graduation path: if the advisor ever steps away, the notary system is already staffed
  and the org runs the builder themselves. (Consistent with ADR-0011's three roles —
  requester / notary / advisor, advisor never signs — the upsell moves requester and
  notary in-house.)
- **The audit story starts on day zero.** When a prospect converts, the engagement
  archives into the workspace as the Audit Register's first entries: the captured
  model's provenance (who said what on the diagnostic call, when) is entry #001.

## Consequences

- Demo: the rail now carries the three group labels (v5.7); a full restructure with a
  company switcher on the engagement surfaces is deliberately deferred.
- Product (`advisor-os`): routing should treat engagement state (prospect-scoped,
  terminal) and workspace state (client-scoped, permanent) as distinct lifecycles, with
  a promotion step between them that writes the provenance entry.
- Pricing surfaces map onto the three surfaces: diagnostic fee at the engagement's end;
  retainer for the workspace; requester-lens + in-house notary as an install-tier upsell.
- The explainer figures land accordingly: Fig. 01 (framework dataflow) becomes the
  Company Model's lineage view and a Constraint Reveal presenter moment; Fig. 02
  (living system) is the shape of the workspace's landing view (the Pulse).
