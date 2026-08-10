# Instinct — system-of-record wiki

This repo is the design system of record for **Instinct**: vision, canonical flow, architecture,
decisions, specs, and the source-repo harvest map. It is documentation, not application code
([ADR-0008](docs/adr/0008-instinct-repo-is-docs-only.md)). Changes here are edits to the shared
understanding.

## Orientation

- **Vocabulary:** [CONTEXT.md](CONTEXT.md) — use these terms everywhere; never revive legacy names
  (Call Module, Company Brain, tier-numbered offers). The old-name lookup is the
  [Component Register](docs/components/README.md).
- **Spine:** [docs/02-system-flow.md](docs/02-system-flow.md). Reading order in [README.md](README.md).
- **Decisions:** [docs/adr/](docs/adr/) — one numbered file per decision. If your change alters
  what gets built, add or supersede an ADR; don't bury the decision in prose.
- **docs/archive/** is history. Never cite it as current; never edit it except to fix a link.
- **New component ⇒ register row first** in docs/components/README.md.
- **Planning:** build in vertical slices — slices are roadmap phases, never components. One open
  wayfinder map at a time, scoped to the current phase's exit criteria (`wayfinder:map` label on
  the tracker); a new phase opens a new map, and the old one closes with a disposition comment.
  Current: [Phase 2 map (#23)](https://github.com/mattrob333/instinct/issues/23), snapshot in
  docs/wayfinder/.
- **IA of record:** [ADR-0015](docs/adr/0015-dashboard-ia-engagement-vs-workspace.md) —
  Engagement (funnel) → creates → Workspace (place, front door = the **Pulse**). Vocabulary
  for all of it is in CONTEXT.md.
- **Marketing site:** *The Strategy Stack* lives in
  [`mattrob333/Business-Workflows-Website`](https://github.com/mattrob333/Business-Workflows-Website)
  (branch `dev`, governed by its own `docs/00-LAW.md`). Interactive explainer figures for the
  essays live here in [docs/explainers/](docs/explainers/README.md).
- **Build method** (settled 2026-08-07): wayfinder charts the phase; Factory gates each
  feature; the Standards govern the build — [docs/agents/build-method.md](docs/agents/build-method.md).
  Product code lives in [`mattrob333/advisor-os`](https://github.com/mattrob333/advisor-os)
  (branch `dev`); feature plan folders live there too, beside the code.

## Clickable demo & published artifacts

The end-to-end clickable prototype lives in [docs/demo/](docs/demo/README.md) — a single-file SPA
(`instinct-demo.html`) assembled from layered sources in `docs/demo/src/` (`python3 assemble.py`
rebuilds it). The demo README documents the architecture, the rebuild/verify steps, and a
**"Next session — pick up here"** section listing exactly where work resumes. Read it before
touching the demo.

Published artifact URLs (live links Matt shares — keep them stable):

- Demo: https://claude.ai/code/artifact/83557a93-ea57-4eaf-9040-6ce662a7dd80
- Design direction: https://claude.ai/code/artifact/77e48c00-9bb7-4825-b80a-9f10930abe90
- Signet dark full-screen: https://claude.ai/code/artifact/4ecbc807-98b4-4900-a5fe-166bae6df6e1

**Republishing from a new session requires passing the existing URL as the Artifact tool's `url`
parameter** — otherwise a new URL is minted and the shared links go stale.

Demo rules: amber is reserved for the constraint; the demo company (Driftline) stays fictional —
never attach invented facts to a real business; the demo is a design artifact under ADR-0008,
product code unifies in `advisor-os`.

## Agent skills

Installed from [mattpocock/skills](https://github.com/mattpocock/skills) via
`npx skills add` (project scope, copied — the files in `.claude/skills/` are ours to edit).
`skills-lock.json` pins the sources; `npx skills update` pulls upstream changes.

### Issue tracker

GitHub Issues on `mattrob333/instinct`, driven through the GitHub **MCP** tools rather than
the `gh` CLI (`gh` isn't available in this environment). See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context — `CONTEXT.md` and `docs/adr/` at the repo root, maintained via `/domain-modeling`.
See `docs/agents/domain.md`.
