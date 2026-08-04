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
  Current: [Phase 1 map (#12)](https://github.com/mattrob333/instinct/issues/12), snapshot in
  docs/wayfinder/.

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
