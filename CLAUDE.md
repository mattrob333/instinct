# Tier 4 System Wiki

This repo is the written system — the thesis, the system map, the Call Module spec, the
business model, the Company Brain standard, and a page per component. It is documentation,
not application code. Changes here are edits to the shared understanding.

## Agent skills

Installed from [mattpocock/skills](https://github.com/mattpocock/skills) via
`npx skills add` (project scope, copied — the files in `.claude/skills/` are ours to edit).
`skills-lock.json` pins the sources; `npx skills update` pulls upstream changes.

### Issue tracker

GitHub Issues on `mattrob333/instinct`, driven through the GitHub **MCP** tools rather than
the `gh` CLI (`gh` isn't available in this environment). See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context — one `CONTEXT.md` and `docs/adr/` at the repo root, both created lazily by
`/domain-modeling` when a term or decision actually gets resolved. See `docs/agents/domain.md`.
