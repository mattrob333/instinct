# Instinct — The Living Company Operating Model

> **One line:** Instinct helps a company understand itself well enough to know what matters,
> decide what to change, and safely increase its capacity to act.
>
> **The motion:** A guided visual diagnostic — runnable by a trained salesperson, not just an
> expert — maps the business, its people, and its systems into a living company model. The model
> surfaces the constraint on throughput. Governed AI agents and human interventions are prescribed
> against that constraint, deployed onto whatever runtime the client already uses, and kept honest
> by a weekly operating review that feeds outcomes back into the model.

This repository is the **system of record for the design of Instinct** — the docs, the
architecture, the decisions, and the map of the source repositories the product is being unified
from. It is documentation, not application code ([ADR-0008](docs/adr/0008-instinct-repo-is-docs-only.md)).
**The product code lives in [`mattrob333/advisor-os`](https://github.com/mattrob333/advisor-os)**
(branch `dev`) — built to this repo's architecture ([07-backend](docs/07-backend.md)), governed by
the [build method](docs/agents/build-method.md). This repo decides; that repo executes.

## Read this repo in order

| # | Doc | What it answers |
|---|---|---|
| — | [CONTEXT.md](CONTEXT.md) | What every term means. Read first; the whole repo speaks this vocabulary. |
| 1 | [Vision](docs/01-vision.md) | Why Instinct exists, what it is and is not, the loop it runs |
| 2 | [System Flow](docs/02-system-flow.md) | The canonical end-to-end flow, intake to operating retainer — **the spine document** |
| 3 | [Architecture](docs/03-architecture.md) | Services, how they feed each other, the domain model, deployment posture |
| 4 | [Market](docs/04-market.md) | The landscape, where existing tools stop, and our unique value |
| 5 | [Business](docs/05-business.md) | Offers, channel, moat, and the path to acquisition or IPO |
| 6 | [Roadmap](docs/06-roadmap.md) | Build phases and exit criteria; what we are deliberately not building yet |
| 7 | [Backend](docs/07-backend.md) | The backend architecture of record: three planes + one ledger, the single write path, pipelines, harness, MCP topology, build order |
| — | [The essays](docs/essays/) | The framing narratives: [#1 Nobody Has Written the Program](docs/essays/nobody-has-written-the-program.md) (frameworks as the IR, agents as the runtime) and [#2 The Compiler Arrives](docs/essays/the-compiler-arrives.md) (the full fifteen-framework stack running as one system — the PRO-tier north star) |
| — | [Source Repos](docs/source-repos.md) | Every prior repo: URL, what it holds, what gets harvested — plus pattern sources (e.g. Waveforge) whose ideas were adopted without their code |
| — | [Component Register](docs/components/README.md) | Per-service lookup: internal name → service → what the customer sees |
| — | [Clickable Demo](docs/demo/README.md) | The end-to-end clickable prototype (single HTML file), its source layers, rebuild instructions, and where the next session picks up |
| — | [Specs](docs/specs/) | Engineering depth: [diagnostic](docs/specs/diagnostic.md), [company model](docs/specs/company-model.md), [prototype plan](docs/specs/prototype-plan.md), backend ([data model](docs/specs/backend-data-model.md) · [agent runtime](docs/specs/backend-agent-runtime.md) · [pipelines](docs/specs/backend-pipelines.md)), [managed delivery](docs/specs/managed-delivery.md) |
| — | [ADRs](docs/adr/) | Every decision that shapes the system, with its reasoning, one file each |

**Fast paths.** New to the project → CONTEXT, 1, 2. Building it → 2, 3, 7, Specs, Source Repos.
Selling it → 1, 4, 5. Seeing it → open [docs/demo/instinct-demo.html](docs/demo/instinct-demo.html)
in a browser (fully offline, seed data for the fictional Driftline Coffee Roasters).

## The product in one table

| Stage | What happens | What it produces |
|---|---|---|
| **Intake** | Advisor enters company, URL, contact, engagement type | A workspace |
| **Research** | Public-data investigation before any call | Draft business model canvas, assumed value chain, competitor + best-in-class peer set, gap-targeted call questions |
| **Diagnostic Session** | Guided visual call: each canvas section vs. best-in-class | Verified facts, per-section delta scores, captured value chain |
| **Org Audit** | Roster → org chart → roles → responsibilities → tasks (mandatory) | The people map; the authority baseline |
| **Constraint & Prescription** | Gap analysis across business + people + systems | The constraint, the intervention plan |
| **Agent Build** | Personas + tool scopes + human approvals | Governed, runtime-agnostic agent manifests |
| **Deploy** | Manifest export to the client's stack | Working agents on Copilot / Slack / Hermes / whatever they run |
| **Operate & Improve** | Weekly operating review; resident Strategist runs frameworks | Updated model, throughput metrics on Home, next actions down the org chart |

Detail: [System Flow](docs/02-system-flow.md).

## Working in this repo

Rules that keep this repo from sprawling — binding for humans and agents alike:

1. **One vocabulary.** [CONTEXT.md](CONTEXT.md) defines it. Old names live only in the
   [Component Register](docs/components/README.md) lookup and in [docs/archive/](docs/archive/).
2. **Decisions are ADRs.** If it changes what gets built, it gets a numbered file in
   [docs/adr/](docs/adr/) — not a paragraph buried in a doc.
3. **Archive is history, not truth.** Nothing in `docs/archive/` may be cited as current.
4. **New component ⇒ register row first.** If it isn't in the register, it doesn't exist.
5. Agent workflow, issue tracker, and skills: see [CLAUDE.md](CLAUDE.md) and `docs/agents/`.
