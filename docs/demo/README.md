# Instinct clickable demo

The full end-to-end clickable prototype of Instinct: a single-file SPA that walks the entire
product story — home (advisor portfolio) → intake → research → diagnostic session → constraint
reveal → company model (with systems) → priorities → agent builder → agent roster → audit
register → weekly review — with seed data for
the fictional demo company **Driftline Coffee Roasters** ([demo-company spec](../specs/demo-company.md)).

Built for carrying a colleague or prospect through the product on a call: every screen has an
advisor/client **view switcher** and advisor-only **presenter notes**. This directory is a design
artifact of the docs-only repo ([ADR-0008](../adr/0008-instinct-repo-is-docs-only.md)) — it is the
reference for what gets built in `advisor-os`, not product code itself.

## Files

| File | What it is |
|---|---|
| [`instinct-demo.html`](instinct-demo.html) | **The demo.** Assembled single file (~1.1 MB). Open in any browser; fully offline. |
| [`design-direction.html`](design-direction.html) | The design-direction document that preceded the demo: palette, type, layout principles, annotated screens. |
| [`signet-dark.html`](signet-dark.html) | Matt's real Signet Notary working demo, reskinned to the Instinct dark palette. Embedded in the demo's Governance stop via base64 iframe. |
| [`src/`](src/) | The demo's source layers + assembly script. Edit here, then reassemble. |

## Live artifact URLs

Published as Claude artifacts (same links stay live across republish):

- **Demo:** https://claude.ai/code/artifact/83557a93-ea57-4eaf-9040-6ce662a7dd80
- **Design direction:** https://claude.ai/code/artifact/77e48c00-9bb7-4825-b80a-9f10930abe90
- **Signet dark (full screen):** https://claude.ai/code/artifact/4ecbc807-98b4-4900-a5fe-166bae6df6e1

> **Republishing from a new Claude session:** you MUST pass the artifact's existing URL as the
> `url` parameter of the Artifact tool, or a new URL gets minted and the shared links go stale.
> Same-session republish with the same file path reuses the URL automatically.

## Architecture

Single HTML file assembled from ordered layers. Later `registerScreen(id, …)` calls **override
earlier ones by id** — that's how v3/v4/v5 refined screens without touching earlier layers.

Assembly order (see [`src/assemble.py`](src/assemble.py)):

1. `shell-head.html` — design tokens (both themes via CSS custom properties), base CSS
2. `shell-app.html` — runtime (`registerScreen`, `registerTab`, `render()`, chrome: rail nav,
   view switcher, presenter notesbar, journeybar) + the `DATA` object `D` (all Driftline seed
   data) + state `S` + the 12-stop `JOURNEY`
3. `shell-v2.html` — early refinements
4. run-1 agent modules from `modules.json` — research, model, systems, priorities, agents,
   governance, evidence, review, home
5. v2 modules from `modules-v2.json` — intake, reveal
6. `SIGNET_B64` script tag — base64 of `../signet-dark.html`, regenerated on every assembly
7. `shell-v3.html` — the session screen (canvas/chain/org tabs, chat-composer capture bar,
   BIC talking-point bullets, tab progress marks), plus the **Agent Builder** stop = Signet
   iframe embed (screen id stays `governance`; only the user-facing title changed)
8. `shell-v4.html` — BIC prompt cards for all nine canvas sections (`CARDS`), Systems session
   tab with memory-jogger category rail, Company Model payoff page with **Markdown export**
   (the first lowest-tier deliverable)
9. `shell-v5.html` — Priorities as the interactive theory-of-constraints simulation
10. `shell-v6.html` — Home rebuilt as the **advisor portfolio**: `D.portfolio` (five fictional
    companies), company switcher, per-client constraint/needs-you/since-last-review status;
    client view keeps the single-company operator home
11. `shell-v7.html` — owns the **Agents** screen: inventory grid + per-agent **detail pages**
    (system prompt, model + pin rationale, MCP servers, skills, scopes with citations,
    prohibited list, oversight, lifecycle — the manifest made readable; `CFG` dict), and the
    **Audit Register** stop: the EU-AI-Act-shaped register per
    [`docs/specs/agent-audit-register.md`](../specs/agent-audit-register.md) (six-question page
    one, executive inventory, control verdicts, one standardized record per agent, attestation
    chain). The standalone Systems stop is folded into the Company Model page (section 04, in
    `shell-v4.html`); the journey is 11 stops.

### Key contracts

- `registerScreen(id, {title, crumb, live, views, notes, render(ctx), wire(root, ctx)})`
- `registerTab(id, tab)` — session sub-tabs (canvas / chain / org / systems)
- `ctx = {D, S, view, go, setS, esc, pill, spark}` — `setS(fn)` mutates state and re-renders
- `shell-v3` exposes `window.capBarPub / wireCapBarPub / extractedBlockPub / ORGSVG` so later
  layers can reuse the capture bar
- **Amber is reserved exclusively for the constraint.** Green/grey/red = fact lifecycle.
- Capture grammar: BIC prompt cards → talking-point bullets (click to cross off) →
  bottom-docked chat composer (type or Record) → "Extract facts" → section-tagged facts →
  Save to model. Spec: [`docs/specs/diagnostic.md`](../specs/diagnostic.md).

## Rebuild

```sh
cd docs/demo/src
python3 assemble.py     # regenerates SIGNET_B64 from ../signet-dark.html, writes ../instinct-demo.html
```

Verify with Playwright (chromium is pre-installed in the Claude remote env at
`/opt/pw-browsers/chromium`; pass it as `executablePath`).

## Version history

| Version | What changed |
|---|---|
| v5.9-exp | **Framework Bench stop** *(branch `experiment/framework-bench` only — not on the mainline demo)*: [Fig. 01·B](../explainers/framework-bench.html) embedded via `BENCH_B64` iframe (shell-v10) as stop 03, between Intake and Research Brief — the engagement's engine room: evidence buckets → analyst agents → constraint → Agent Builder handoff ([ADR-0017](../adr/0017-framework-bench-agents-are-analyst-class.md)). Journey → 13 stops. Embedded = browsable roster + buckets + templates; live agent chat needs the claude.ai artifact runtime (see explainers README). Placement under test |
| v1.0 | Agent-fleet first pass — 10 screens, seed data, view switching |
| v2.0 | Intake stop zero, constraint reveal, session sub-tabs (rejected on layout — rebuilt by hand) |
| v3.x | Session rebuilt: real BMC quadrant composition, chat-composer capture, Signet embed, tab progress marks |
| v3.5 | BIC prompt cards on all nine sections, Systems memory-jogger rail, Company Model payoff + Markdown export |
| v3.6 | Priorities theory-of-constraints interactive simulation |
| v4.0 | "Governance · Notary" stop → **Agent Builder**; Agents = built-agent catalog; Home rebuilt as the **advisor portfolio** (company switcher + retainer-client status; client view keeps the operator home) |
| v4.1 | Agent Builder moved **above** Agents (Matt): queue prescribes → Builder signs → Agents is the inventory of what was issued |
| v5.0 | Systems folded into the Company Model page (journey → 11 stops); per-agent **detail pages** off the inventory (prompt, model, MCP, skills, scopes, oversight); evidence stop rebuilt as the **Agent Audit Register** per ADR-0010 |
| v5.1 | **Signet recast to Driftline** (seed module + inline strings: Sam Delgado requester, Maya Torres notary, sample-tracker agent, Driftline Base v1.2 rules P-2.3/P-4.1/P-6.0); **activation strip** on the Agent Builder (notary + corpus + gate, per ADR-0011); Agent Builder client view = requester lens |
| v5.2 | **Home moved to stop 1** (demo opens on the portfolio; "Enter workspace" → Intake); Agents → **Agent Roster**; value-chain steps on the Company Model are **clickable** with a description panel; Priorities gains the ⚠ marker on the binding bar, subtle left-to-right flow arrows, and **expandable queue rows** (constraint story + relief plan, agents described); redundant Agent Builder header row removed |
| v5.3 | Constraint Reveal gate is now the **order form**: base-audit deliverables (canvas, chain, systems, org) + selectable add-on workflows (Watering Holes Map, Content OS, Positioning Sprint) and a Run All button, with queued add-ons shown after the verdict; **scroll preserved on same-screen re-renders** (chain clicks no longer jump to top — fixed in `render()`); **org chart people are clickable** with role/responsibility/task panels; **Corpus section (05)** on the Company Model with mock upload — the documents the Agent Builder compiles from; systems-table row-height bug fixed (`.app` class collision) |
| v5.4 | **The closer** (shell-v8 + reveal patch): Constraint Reveal becomes a two-column close — order form left, "Complete the diagnostic" panel right with email capture, order summary, ROI line per add-on, and post-run "captured model sent → book the findings walk-through" strip (second-call strategy); **Research Brief rebuilt** with real hierarchy, signal tags on the two constraint clues, a Market Signals row, and question **lineage** ("exists because the public record can't answer it — already loaded into the session"); **Weekly Review rebuilt as the ritual** (attendee avatars, Invite, Join-the-call, Fireflies-capturing chip, keep-the-model-fresh refresh buttons); **inline icon set** (`IC()` in shell-app) used in section kickers app-wide; session BMC minimap ~20% bigger, saved sections get green dots, progress bar removed; bottleneck-candidate honesty copy on the chain tab (+ spec rule); Audit Register: per-row equal-height record blocks + **filter-by-system** chips |
| v5.5 | **Value-ledger card** on the Weekly Review (per [ADR-0012](../adr/0012-managed-role-delivery-model.md) / [managed-delivery spec](../specs/managed-delivery.md)): five task rows with est. human time returned, 4× *baseline confirmed* / 1× *baseline needed* pills, total rendered as a client-confirmed floor ("11.0h · @$75/hr ≈ $825"), never-invent-a-number footer |
| v5.8 | **The Pulse** (shell-v9, stop 06 — the workspace front door per ADR-0015): the living-system explainer rebuilt native — Driftline cast, demo tokens, amber only on the constraint banner + constraint-touching verdicts. Deterministic 9-event reel (pause/step/replay): review corroboration, café inquiry → governed ticket with **gate G-1**, watch-feed rivalry signal, parked cost event, Maya's signed approval → attestation #a41f, standing-order conversion, and **the constraint moving** (wholesale → roast capacity) with plan re-sequence. **Sources drawer** names the three feed registries (System Catalog / **Watering Holes Map add-on → watch feeds** / org rituals); ticket detail shows lineage, RACI, scopes, gate, and the **projection trail** ("the ticket lives here, the work happens where people already are — Slack today; approvals only in-app"). Company Model person panel gains **My work · routed from the Pulse**; Watering Holes card on the reveal now says it wires the watch feeds |
| v5.7 | **Rail groups** ([ADR-0015](../adr/0015-dashboard-ia-engagement-vs-workspace.md)): the flat 11-stop journey is grouped into **The practice** (Home) / **The engagement** (Intake → Constraint Reveal, the per-prospect funnel ending at the paid diagnostic) / **Company workspace** (Company Model → Weekly Review, the per-client place the retainer buys). Keyed by screen id in `shell-app`'s nav builder so layer-rewritten JOURNEYs keep their groups; full restructure (company switcher on engagement surfaces) deliberately deferred |
| v5.6 | **UI pass, four screens** (Opus-agent fan-out, file-exclusive): Research Brief opens on an **identity hero** (name, plain-English what-they-do, meta chips, revenue-mix bar) with columns flipped and a new **public-footprint** card (Google Business, LinkedIn, Instagram, press, job post); session **BMC canvas pops** (card-fill cells, board mat + shadow) and the **org tab** gains call-cohort highlighting ("invite cohort"), all-nodes clickable, and a **person-intelligence panel** (AI familiarity, tools, lives-in, contact rhythm, calendar, "hands off first") filled by new interview questions Q4–Q7; Constraint Reveal naming unified on **"Complete the diagnostic"** (the word "audit" retired from the stop) with **green ROI chips** derived from the captured model (≈$31k/yr per café account) mirrored on the order card; Priorities gets 26px SVG flow arrows and a one-bottleneck render latch; **Signet identity bar** (signed-in requester/notary bound to the session toggle), author role chips on every message, public-square channel topic, composer identity hints — plus a stale pre-Driftline cast name fixed (current) |

---

## Next session — pick up here

**IA decisions settled 2026-08-10 ([ADR-0015](../adr/0015-dashboard-ia-engagement-vs-workspace.md)):**
engagement = funnel, workspace = place; Pulse is the retainer's headline; Agent Builder
is the advisor's bench with a client requester-lens + **in-house notary** as the
install-tier upsell (the graduation path); the engagement archives into the Audit
Register as entry #001 on conversion. **Shipped:** rail groups (v5.7) and the Pulse
itself (v5.8, stop 06 — reel, Sources drawer, governed-ticket projection trails, My
Work on the model's org panel). **Still deferred from the ADR:** the Company Model
lineage view (Fig. 01 shape — "how we know", click a fact → which framework produced
it), the company switcher on engagement surfaces, and the day-zero provenance entry
(#001) rendered in the Audit Register. Explainer figures live in
[`docs/explainers/`](../explainers/README.md) — re-grade their amber + self-host fonts
before embedding anywhere official; the Pulse is the native re-grade of Fig. 02.

Shipped through **v5.0**: Agent Builder stop (above Agents), advisor-portfolio Home, Systems
folded into the Company Model page, per-agent detail pages, and the Audit Register (ADR-0010).
Matt has seen the Agents/Agent Builder area; he has **not yet reviewed** the portfolio Home, the
agent detail pages, or the Audit Register — expect critique rounds; his bar is Apple-grade.

**The Agent Builder operating model is confirmed and shipped (v5.1, ADR-0011):** three roles,
three surfaces — requester / notary / advisor, and the advisor never signs. The Signet embed is
recast to Driftline (the seed lives gzip+base64 in the bundle's `__bundler/manifest` block —
the recast script pattern is in this session's history; the seed module itself is the
documented retarget seam). The Agent Builder stop carries the activation strip and a client
(requester-lens) view.

**Matt has reviewed** the Agent Builder area, Constraint Reveal, and Company Model (v5.2/v5.3
incorporate his notes). **Not yet reviewed:** the portfolio Home, the agent detail pages, and
the Audit Register — expect critique rounds; his bar is Apple-grade.

**Backend definition has begun (2026-08-05):** the architecture of record is
[docs/07-backend.md](../07-backend.md) with three deep specs
([data model](../specs/backend-data-model.md) · [agent runtime](../specs/backend-agent-runtime.md)
· [pipelines](../specs/backend-pipelines.md)). Wiring code lands in `advisor-os` (ADR-0008) —
that repo needs to be attached to a session before implementation starts. The demo remains the
reference rendering for every backend surface.

**Wesco design-partner track:** the ranked build list for the enterprise demo lives in
[`docs/partners/wesco-design-partner-brief.md`](../partners/wesco-design-partner-brief.md) —
first items: the enterprise AP/SOX Signet seed (the *original* Signet cast, re-warmed),
the privileged-creator demo, and the runtime-SoD rule.

Also queued (documented, not started):

- **React Flow org chart** — the Pedigree repo has a React Flow org-chart component Matt rates
  highly; the demo's SVG chart is a stand-in. When product code starts in `advisor-os`, harvest
  that component for the org surfaces (session org tab + Company Model org section).

- A fuller notary-setup *flow* (walking through the appointment and corpus ingestion as
  screens, not just the activation strip) — see "Setup prerequisites" in
  [`docs/components/signet.md`](../components/signet.md).
- Phase 1 [map #12](https://github.com/mattrob333/instinct/issues/12) closed with disposition
  (2026-08-06) — the demo delivered its destination. Current map:
  [Phase 2 — Backend v0 (#23)](https://github.com/mattrob333/instinct/issues/23);
  [#16](https://github.com/mattrob333/instinct/issues/16) (user-test protocol) carried over.

Standing constraints to preserve:

- **Fictional-company rule** — never attach invented facts or weaknesses to a real business in
  demo material. Driftline is deliberately fictional.
- **Docs-only repo** (ADR-0008) — product code unifies in `advisor-os`; this demo is a design
  artifact.
- Amber = constraint only. Both themes must keep working (`prefers-color-scheme` +
  `:root[data-theme]`).
- Republish artifacts **with the `url` parameter** from a new session (URLs above).
