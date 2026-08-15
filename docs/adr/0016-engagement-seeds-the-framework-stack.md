# 0016 — The engagement seeds the framework stack

Date: 2026-08-14 · Status: accepted

## Context

Two working systems described the same product from opposite ends. Instinct's engagement
(stages 1–5) captures a verified company model through guided one-on-one interviews — canvas,
value chain, org chart, systems — but the essay-promised framework stack downstream of it was
marked "harness built, manifests unwritten." Liveframeworks
([source-repos](../source-repos.md), [component page](../components/liveframeworks.md)) is that
stack already running — sixteen connected framework agents with a typed dependency graph,
readiness/"wakes" scheduling, and staleness propagation — but it feeds on thin intake: one URL,
one paragraph, and pasted templates, so its frameworks compute from public-data guesses rather
than verified facts.

Neither repo named the other. The seam between them is ADR-0015's conversion moment, which
already says the engagement's captured model seeds the workspace.

## Decision

**The engagement's captured model is the framework stack's intake.** One flow, three acts:

1. **Engagement (stages 1–5, unchanged):** the guided session captures verified facts —
   canvas deltas, value chain, org audit, System Catalog — into Model/Memory. The session's
   capture lanes are the framework stack's intake buckets, collected conversationally;
   Liveframeworks' interview templates fold into the BIC question sets where stronger.
2. **Ignition (the conversion seam):** on engagement → workspace conversion, the captured
   model triggers the framework cascade. The BMC verifies → terrain frameworks wake → routing →
   customer layer → wiring → the constraint recomputes. Readiness, the wakes-count
   recommendation, and next-step guidance use Liveframeworks' mechanics (single readiness rule,
   simulate-completion wakes counts, recommended-path-first). The frameworks now compute from
   verified facts with provenance, not website guesses.
3. **Workspace (stage 8):** the Pulse's "classify against the frameworks, re-run what's
   affected" is Liveframeworks' staleness propagation generalized from click scale to event
   scale, over Model/Memory instead of localStorage.

Sub-decisions settled with it:

- **Liveframeworks registers as a primary source** with three named harvests (graph +
  scheduling; run harness + artifact model; the sixteen manifests) — and, uniquely, stays live
  un-archived as the public PRO-tier demo and essay #2's clickable companion.
- **One store of record.** Framework artifacts become Framework Runs writing typed variables +
  fact records into Model/Memory; `lf:*` localStorage is prototype persistence only.
- **Amber re-grades on harvest.** Liveframeworks uses amber as identity; the demo's law —
  amber is reserved exclusively for the constraint — wins in Instinct surfaces. The
  field-manual identity (ink, 1px rules, mono, light-paper client-facing default) survives.
- **Personas serve the Strategist.** One resident AI; the sixteen voices are the instruments
  it plays, surfaced as artifact bylines, never a roster the client navigates.
- **The essay's status table updates:** inventory, routing, and listening layers move from
  "manifests unwritten" to "written in Liveframeworks, harvest pending."

## Consequences

- The demo needs one connective beat: after the Company Model payoff, show the stack waking
  (the wakes cascade in Instinct's language) — the missing scene between "we mapped your
  business" and the Pulse, and the scene that sells the retainer.
- Harvest commits in `advisor-os` cite `source: Liveframeworks@<ref>` per the harvest rules.
- Liveframeworks' own roadmap (persistence + shareable brief, per its PRODUCT.md) and the
  backend's Phase 2 are the same milestone approached from two ends; persistence work should
  land once, in the backend's single write path, not twice.
