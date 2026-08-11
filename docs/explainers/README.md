# Explainers — interactive figures for the thesis

Self-contained HTML explainers, authored by Matt (with AI, in companion sessions) as
figures to the essays. Open any file in a browser; no build step.

| File | Figure | What it shows |
|---|---|---|
| [framework-dataflow.html](framework-dataflow.html) | Fig. 01 — System Schematic | How data flows through the frameworks: intake → BMC ("the save file") → terrain/inventory/routing/customer/wiring layers → Theory of Constraints (the conductor) → RACI + capability layer. Click any node to inspect what it reads, computes, and feeds. |
| [framework-bench.html](framework-bench.html) | Fig. 01·B — The Framework Bench | Fig. 01 made *runnable*: each framework personified as an analyst agent with a voice, tools, and working documents; eight evidence buckets (interview templates + paste/upload, persisted); talk to any agent — replies grounded in the loaded evidence via live model calls — and a `[SATISFIED]` cascade wakes the agents downstream, ending in a handoff to the Agent Builder. The engagement's research-brief engine drawn as a bench of specialists ([ADR-0017](../adr/0017-framework-bench-agents-are-analyst-class.md)). |
| [living-system.html](living-system.html) | Fig. 02 — Live Operation | The pipeline running continuously: events stream in (research, meetings, tickets), an agent classifies each against the frameworks, updates shared state, re-checks the constraint, and routes work to agents and humans — approval gates, attestation trail, and a constraint move mid-reel. |

Fig. 01·B is published as a live artifact (republish with the `url` parameter to keep the
link stable): https://claude.ai/code/artifact/ee1a7980-0749-4101-9bf1-eb627be169f6

They pair with the essays: Fig. 01 is *"Nobody Has Written the Program"* drawn as a
schematic; Fig. 02 is *"The Compiler Arrives"* running. Candidate uses: marketing-site
embeds, presenter material during the Constraint Reveal, and reference for the product's
lineage and pulse views (see the design discussion in the tracker / session notes).

## Known deltas from the design system (fix before folding into demo or site)

- **Shown vs. run** ([ADR-0016](../adr/0016-frameworks-shown-vs-run.md)). Fig. 01 draws all
  fifteen frameworks *executing* — reading state, producing outputs. That is the target
  system, not the running one: today seven of those nodes (BMC, Five Forces, SWOT→TOWS,
  JTBD, Balanced Scorecard, Theory of Constraints, RACI — plus the value chain, which the
  figure doesn't draw) are live only as the Pulse's eight-id **classification vocabulary**;
  no framework output is computed or stored. Execution is roadmap Phase 4. The figure's
  footer now says so; any embed must keep that disclosure — canonical wording in the ADR.
  Fig. 01·B is the *conversational prototype* of execution (ADR-0007: prototype before
  infrastructure) — its footer carries the prototype variant of the disclosure.
- **Fig. 01·B's live chat needs the claude.ai artifact runtime.** The agent chat calls the
  Anthropic API keylessly, which only the claude.ai artifact runtime proxies; anywhere else
  (local file, this repo's pages, an embed) it degrades honestly — roster, buckets, and
  templates all work, chat reports no model connection. Bucket storage falls back
  `window.storage` → `localStorage` → in-memory.
- **Amber usage predates the amber law.** Both figures use amber as a general accent
  (eyebrows, selection states, agent chips, stage numbers). In the Instinct design
  system amber is reserved for the binding constraint only — Fig. 02's constraint
  banner is correct; most other amber would re-grade to the flow/ink palette.
- **Google Fonts via CDN** (`fonts.googleapis.com`). Self-host (as the demo and the
  Strategy Stack site do) before embedding anywhere with a CSP or offline requirement.
  Fig. 01·B loads them **non-blocking** (`media="print"` swap) — a pending stylesheet
  blocks script execution, which offline meant the bench never booted; it now falls back
  to the system mono stack when the CDN is unreachable.
- Palette and vocabulary are close to, but not identical with, `CONTEXT.md` — treat the
  canonical vocabulary as governing if wording diverges.

These are reference artifacts under ADR-0008 (docs-only repo): they explain the system;
product code lives in `advisor-os`.
