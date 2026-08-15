# Component Register

**The one table that says what each thing is.** If a name in this repo confuses you, it's in here.

Three levels, and keeping them apart is most of the clarity:

- **Instinct** is the product. There is exactly one, and the customer only ever sees this.
- **Services** are what the platform is made of. The customer never sees these names.
- **Repos** are where code currently lives. They map to services messily, because they grew separately — that's history, not architecture.

> The user sees one Instinct workspace. The platform may contain many services, but the product
> should not expose the history of how those services were created. — [09-naming-architecture](../archive/09-naming-architecture.md)

## The register

| Service | What it does | User sees | Built as | Status |
|---|---|---|---|---|
| **Research** | Public research before a session: sources, competitors, market signals, confidence-scored claims | inside **Diagnostic** | Tier4flywheel | Built — full code audit, 40 passing tests |
| **Session** | The live guided call: best-in-class overlay, live capture, confirm/reject, delta scoring | **Diagnostic** | Call Module (spec only) + Meridian fork | Spec'd, not built — [02-call-module-spec](../specs/diagnostic.md) |
| **Model** | Canonical company entities, facts, relationships, decisions — the center of gravity | **Company Model** | Super BMC app | Partly built |
| **Framework** | Framework contracts, workflows, typed variables, artifacts | **Frameworks** (inside Company Model) | Super BMC / Atlas, ai-skill-index, [Liveframeworks](liveframeworks.md) | Partly built — Hormozi Brain OS, Positioning Sprint; the sixteen-agent stack runs standalone in Liveframeworks ([ADR-0016](../adr/0016-engagement-seeds-the-framework-stack.md)) |
| **Gap** | Turns the model into a ranked constraint and prescribed interventions | **Priorities** | — | **Not started — no owner** |
| **Organization** | People, roles, responsibilities, tasks, ownership, decision rights | **People** | MiniPedigree | Schemas spec'd — Authority Baseline v0.1 |
| **Capability** | Applications, integrations, APIs, MCP servers, access scopes, system owners | **Systems** | MiniPedigree | Schemas spec'd — System Catalog v0.1 |
| **Agent** | Persona and manifest generation, agent definitions, execution state | **Agents** | Personasmith, Soulwright | Personasmith v3 built as prompts |
| **Governance** | Authority, rule packs, approval gates, attestations, evidence packets | **Agent Builder** | Signet / Notary | Spec v0.2 + Claude Design prototype |
| **Collaboration** | Human-and-agent rooms, outputs, decisions, open items | **Workrooms** | Buzz fork | Prototype — 156 persona packs converted |
| **Maintenance** | Intake, conflict detection, staleness, review queues, freshness | **Memory** | Fireflies intake (unbuilt) | Standard defined — [05-second-brain-standard](../specs/company-model.md) |
| **Pulse** | The workspace front door: continuous intake (systems + watch feeds + rituals) → framework classification → constraint check → routed, governed work | **Pulse** | living-system explainer → demo v5.8 stop 06 | Demo built ([ADR-0015](../adr/0015-dashboard-ia-engagement-vs-workspace.md)); product not started |

Eleven services, ten product areas — plus **Home**, which is a view over all of them rather than a
service of its own.

## Old name → what it actually is

Every name you'll hit in older docs, commit messages, or the other repos:

| You'll see | It means |
|---|---|
| Advisor OS, CompanyOS | **Instinct itself** — the app shell, not a component |
| Tier4flywheel, Audit Tool | Research service (plus the report pipeline around it) |
| Call Module | Session service → **Diagnostic** |
| Company Brain, second brain | Model service + Maintenance service — **it was always two jobs** |
| Super BMC | Ambiguous — a repo, a backend, an ontology, *and* a workflow engine. Prefer Model service or Framework service, whichever you mean |
| Atlas | The orchestrator agent inside the Framework service |
| Offer OS | One workflow in the framework library, not a product |
| Pedigree, MiniPedigree | Organization service → **People** |
| System Catalog | Capability service → **Systems**. Lives in the MiniPedigree repo but is its own service |
| Signet, Notary | Governance service → **Agent Builder** |
| Personasmith | Agent service — the persona generator |
| Soulwright | Agent service — the SOUL.md + AGENTS.md format it emits |
| Buzz, Buzz Roundtable | Collaboration service → **Workrooms** |
| LiveFrameworks, the Cartographer/Conductor/etc. | Framework service (+ Strategist prototype) — the running framework stack; the agent voices are the Strategist's instruments ([liveframeworks.md](liveframeworks.md)) |
| Homeslice | **Not part of the product.** Matt's personal Hermes instance — proof the pattern works |

## Open ownership

Two things the system needs that no repo currently owns. Both sit on the revenue path, so they
matter more than their absence suggests:

- **Gap service.** The hinge: `model → constraint → prescribed intervention`. It's the seam
  between the Operating Map and the Operating Retainer in the [offer ladder](../05-business.md) —
  the part that is the durable business. First-class per
  [ADR-0005](../adr/0005-gap-analysis-first-class.md); still has no repo and no owner.
- **Weekly Operating Review.** Now defined as a ritual, not a service: run through Collaboration,
  transcript ingested by Maintenance, outputs surfaced by the Strategist
  ([02-system-flow](../02-system-flow.md), stage 8). What remains open is who *builds* the intake
  path — the Fireflies/transcript pipeline is unbuilt.

## Rules that keep this from sprawling again

1. **One product name.** Instinct. Module names are plain-language and describe the user's job.
2. **A service is named once.** If you need a second name for the same thing, the first name was wrong.
3. **Repos are implementation detail.** A repo may hold several services; a service may span repos. Never let a repo name reach the interface.
4. **New component ⇒ new row here first.** If it isn't in this table, it doesn't exist yet.

## Per-component detail

The pages beside this one carry the depth — market position, specs, design partners, open
threads. They are written in the older vocabulary; this register is the bridge until they're
rewritten.

[Advisor OS](advisor-os.md) · [Audit Tool](audit-tool.md) · [Super BMC/Atlas](super-bmc-atlas.md) ·
[Pedigree](pedigree.md) · [System Catalog](system-catalog.md) · [Gap Analysis](gap-analysis.md) ·
[Signet](signet.md) · [Personasmith](personasmith.md) · [Buzz Roundtable](buzz-roundtable.md) ·
[Liveframeworks](liveframeworks.md)

Each page now opens with a header block naming its service, product area, repo, and status, so a
page read on its own still tells you what it is.
