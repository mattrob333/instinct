# Wayfinder map — Phase 1: Clickable Visual Prototype

Snapshot of the map charted on 2026-08-04. **The canonical artifact is the issue tracker:**
[Map: Phase 1 — Clickable Visual Prototype (#12)](https://github.com/mattrob333/instinct/issues/12).
This copy exists so the map is reviewable in a diff; it drifts as tickets resolve — re-snapshot
rather than editing in place. Supersedes the [Call Module v1 map](call-module-v1-map.md) (#2, closed).

## The planning rule this map runs under

**Slices are roadmap phases, not components.** One open map at a time, scoped to the current
phase's exit criteria; a new phase opens a new map. Component-sliced planning defers every seam
to the end — and the seams are where the risk lives.

## Destination

A clickable, seed-data visual prototype that proves the product story — done when
[Roadmap](../06-roadmap.md) Phase 1's exit criteria are met: unfamiliar users can explain the
full loop; users distinguish evidence, model, constraint, and intervention; advisors can
facilitate the diagnostic from the interface; recurring value is visible; the required data
objects are clear.

## Tickets as charted

| Ticket | Type | Blocked by |
|---|---|---|
| [Pick the demo company and its constraint narrative](https://github.com/mattrob333/instinct/issues/13) | grilling | — |
| [Revise the prototype-plan scenes for ADR-0002 and ADR-0003](https://github.com/mattrob333/instinct/issues/14) | task | — |
| [Build the demo company seed dataset](https://github.com/mattrob333/instinct/issues/15) | task | #13 |
| [Prototype the three-lane diagnostic canvas](https://github.com/mattrob333/instinct/issues/9) | prototype | #13 |
| [Define the user-test protocol for the prototype](https://github.com/mattrob333/instinct/issues/16) | grilling | #13 |
| [Scope the session capture surface](https://github.com/mattrob333/instinct/issues/17) | grilling | — |

**Decisions so far:** [#13 resolved 2026-08-05](https://github.com/mattrob333/instinct/issues/13)
— the demo company is **Driftline Coffee Roasters** (fictional 8-person roaster; constraint =
wholesale sample-to-quote lag; Wholesale Desk agent exports to Slack). Full narrative:
[`docs/specs/demo-company.md`](../specs/demo-company.md).

**Frontier now:** #15 (seed dataset), #9 (canvas prototype), #16 (test protocol) — all unblocked
by #13 — plus #14 (scene revision) and #17 (capture-surface scope, added 2026-08-04 after the
design-direction review settled the capture *model*: live transcription primary, one-tap
judgment, post-call backstop).

**Prototype status (2026-08-05):** the clickable demo now exists ahead of the ticketed build —
a full 12-stop single-file prototype in [docs/demo/](../demo/README.md) (v3.6), with Driftline
seed data, the diagnostic capture surface, the theory-of-constraints Priorities page, and the
Signet governance embed. It substantially advances #9 (canvas prototype) and #15 (seed dataset)
and gives #16 (test protocol) its test object; those tickets should be re-scoped against it
rather than started from zero. Next demo work is listed in the demo README's
"Next session — pick up here" section.

## Shape

One root — the demo-company decision — with three dependents, plus one free-standing spec task.
Deliberately small: Phase 1 is a build phase, so this map carries decisions and lets the roadmap's
30-day sequence carry the build; new build tickets join as `wayfinder:task` when their upstream
decisions clear (execution override recorded in the map's Notes).

## Disposition of the superseded map (#2)

Resolved: which codebase (#3 → `advisor-os`, ADR-0008). Carried: canvas prototype (#9).
Folded: vertical choice (#4 → #13). Deferred with return phases, listed in #12's Out of scope:
fact storage (#5), pipeline seam (#6), research-agent runtime (#10) → Phase 2–3; BIC research
(#7) and template authoring (#8) → Phase 2; Fireflies intake (#11) → Phase 3+.
