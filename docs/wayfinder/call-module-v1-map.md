# Wayfinder map — Call Module v1

> **Historical snapshot (2026-08-03).** Since charting, the repo restructured and decisions moved:
> the spec is now `docs/specs/diagnostic.md`, the roadmap governs sequencing
> ([ADR-0007](../adr/0007-prototype-before-infrastructure.md)), and the vocabulary changed
> ([CONTEXT.md](../../CONTEXT.md)). The map's infrastructure tickets are ahead of phase and its
> names are legacy — re-scope [issue #2](https://github.com/mattrob333/instinct/issues/2) before
> working it. File paths below are as they were at charting time.

Snapshot of the map charted on 2026-08-03. **The canonical artifact is the issue tracker**, not
this file: [Map: Call Module v1 — build-ready spec + first BIC template](https://github.com/mattrob333/instinct/issues/2).
This copy exists so the map is reviewable in a diff and survives independently of GitHub; it will
drift as tickets resolve. Re-snapshot rather than editing in place.

## Destination

A **build-ready spec for Call Module v1** — every decision locked that Jesse and the frontend
would otherwise have to invent — plus **one BIC template authored completely**
(`docs/02-call-module-spec.md` line 113). Done when someone could build the module and run a real
call on it without coming back to ask a question.

## Tickets as charted

| Ticket | Type | Blocked by |
|---|---|---|
| [Which codebase hosts the Call Module?](https://github.com/mattrob333/instinct/issues/3) | grilling | — |
| [Which vertical does the first BIC template target?](https://github.com/mattrob333/instinct/issues/4) | grilling | — |
| [What can Fireflies actually give us for post-call fact enrichment?](https://github.com/mattrob333/instinct/issues/11) | research | — |
| [Where do fact records live, and who owns the table?](https://github.com/mattrob333/instinct/issues/5) | grilling | #3 |
| [What does the Call Module hand Tier4flywheel, and when?](https://github.com/mattrob333/instinct/issues/6) | grilling | #3, #5 |
| [What runs the pre-call research agent, and what happens if it isn't done by call time?](https://github.com/mattrob333/instinct/issues/10) | grilling | #3 |
| [Prototype the three-lane in-call canvas](https://github.com/mattrob333/instinct/issues/9) | prototype | #3 |
| [What does top-decile actually look like, per BMC section, in the chosen vertical?](https://github.com/mattrob333/instinct/issues/7) | research | #4 |
| [Author the first BIC template end to end](https://github.com/mattrob333/instinct/issues/8) | task | #4, #7 |

**Frontier at charting** — open, unblocked, unclaimed: *Which codebase hosts the Call Module?*,
*Which vertical does the first BIC template target?*, and *What can Fireflies actually give us for
post-call fact enrichment?*

## Shape of the map

Two roots, and they don't touch each other:

- **The codebase branch** — where the module lives gates storage, the Tier4flywheel seam, the
  research-agent trigger, and the canvas prototype. Four tickets hang off one decision.
- **The vertical branch** — which vertical gates the BIC research, which gates authoring the
  template. A straight chain, and the only branch that reaches the "template authored" half of
  the destination.

They can be worked in parallel by different sessions. The Fireflies research ticket belongs to
neither and is takeable immediately.

## How this was charted

`/wayfinder` in chart-the-map mode. The destination and the two root decisions came out of a
grilling session; everything the repo already fixes — the three stages, `precall_brief.json`, the
0–3 delta scale, the v1-excludes list — was read from `docs/02-call-module-spec.md` rather than
asked. Charting resolves no tickets by design.

Two deviations from the skill, both recorded on the map itself:

1. **Blocking is a body convention, not a native edge.** GitHub's issue-dependencies API has no
   MCP tool in this environment and there's no `gh` CLI, so each blocked child carries a
   `Blocked by: #n` line — the fallback the skill's GitHub tracker doc allows. The cost is that
   the frontier isn't rendered in GitHub's UI; it has to be computed by reading those lines.
2. **Research subagents were not fired.** The skill's step 5 spins up a `/research` subagent per
   research ticket. Of the two research tickets here, *What does top-decile actually look like…*
   is blocked on the vertical and shouldn't run yet; only the Fireflies ticket is takeable.
