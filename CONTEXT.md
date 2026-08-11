# Instinct — Ubiquitous Language

The vocabulary of the project. Every doc, ticket, commit, and interface string uses these terms.
If a concept you need isn't here, that's a signal: either you're inventing language the project
doesn't use, or there's a real gap — resolve it via `/domain-modeling` and add it.

Old project names (Call Module, Company Brain, Pedigree, Signet…) are **not** current vocabulary;
the [Component Register](docs/components/README.md) maps each one to its replacement.

## The product

| Term | Meaning |
|---|---|
| **Instinct** | The product. The only customer-facing top-level name ([ADR-0001](docs/adr/0001-instinct-sole-product-name.md)). |
| **Advisor** | The person who runs Instinct with a client — including a trained salesperson in an advisor's network. The product must carry the expertise so the operator doesn't have to. |
| **Operator** | The client-side user: an executive or team member who lives in the model day to day. |
| **Workspace** | One client company's instance of Instinct: their model, people, systems, agents, history. |

## The flow

| Term | Meaning |
|---|---|
| **Diagnostic** | The engagement wedge: research → guided session → org audit → constraint. Also the product area that hosts it. |
| **Research Brief** | The pre-call output: draft canvas, assumed value chain, competitor and BIC peer set, call questions targeting what public data couldn't answer. Every claim carries a source and confidence; nothing is fact until verified on the call. |
| **BIC (best-in-class) Template** | A per-vertical profile of what a top-decile operator looks like in each canvas section, with the questions engineered to expose the client's delta. The template library is a compounding asset. |
| **Delta** | The scored gap (0–3) between the client's actual and the BIC profile for one section. |
| **Value Chain Capture** | The part of the session that maps how value actually flows through the company, drawn out by guided questions and recovered from the transcript. |
| **Org Audit** | Roster → org chart → per-person role, responsibilities, and tasks. A mandatory stage of every engagement, not an upsell ([ADR-0002](docs/adr/0002-org-audit-mandatory.md)). |
| **Constraint** | The current limiter on throughput. Instinct is constraint-first: no automation is prescribed before the constraint is identified. |
| **Prescription** | The intervention plan produced by gap analysis. An agent is one intervention type among several (process change, role clarification, measure, integration). |
| **Weekly Operating Review** | The recurring alignment meeting — client team plus advisor. Its transcript is intake: adjustments flow to agents, responsibilities, and tasks; outcomes update the model. This ritual *is* the retainer's ceremony; the Pulse is its continuous counterpart. |
| **Engagement** | The per-prospect funnel: Intake → Research → Session → Org Audit → Constraint Reveal, ending at the **paid diagnostic**. Runs once and ends — by *creating* the Workspace: the captured model seeds it, and the engagement archives in as the Audit Register's first entry ([ADR-0015](docs/adr/0015-dashboard-ia-engagement-vs-workspace.md)). |
| **Pulse** | The Workspace's front door: continuous intake (systems, watch feeds, org rituals) classified against the frameworks, checked against one question — *does this move the constraint?* — and routed as governed work. The diagnostic, still running; the retainer's headline surface ([ADR-0015](docs/adr/0015-dashboard-ia-engagement-vs-workspace.md)). |
| **Watch Feeds** | The external intake register — forums, buyer groups, review sites, competitor channels — installed from the Watering Holes Map add-on at workspace activation. One of the Pulse's three feed registries (System Catalog · watch feeds · org rituals). |

## The model

| Term | Meaning |
|---|---|
| **Company Model** | The structured, living representation of how the company works: customers, offers, value chain, people, tasks, systems, decisions, authority. The center of gravity — everything reads it, writes it, or governs writes to it. |
| **Memory** | The truth-maintenance layer over the model: sources, confidence, lifecycle states, conflicts, staleness, review queues ([ADR-0006](docs/adr/0006-model-memory-split.md)). |
| **Fact Record** | The atomic unit of the model: claim + source + confidence + lifecycle (`unverified → current / rejected`) + sensitivity. Append-only; rejected claims are kept — a rejected public claim is itself intelligence. |
| **Authority Baseline** | Who may approve what: principals, responsibilities → tasks → scopes, approval rights, with per-assertion provenance. |
| **System Catalog** | The machine-side inventory: applications, integrations, APIs, MCP servers, access scopes, and the human owner of each. |
| **Framework** | A codified analytical workflow (e.g. offer design, positioning) that reads model variables and writes back typed variables plus a human artifact. Two senses, kept deliberately distinct: today frameworks are the Pulse's *classification vocabulary* — every event is tagged with the framework it speaks — while framework *execution* (computing and maintaining those outputs) arrives with the Phase 4 intervention engine ([ADR-0016](docs/adr/0016-frameworks-shown-vs-run.md)). |
| **Strategist** | *(provisional name — internally Atlas)* The resident AI that lives in the workspace after setup: answers questions, ingests review transcripts, proactively runs frameworks against current initiatives, and produces on-demand strategy reports that filter down the org chart as tasks. |

## Agents & governance

| Term | Meaning |
|---|---|
| **Notary** | The client-side responsible party who rules on and signs agent issuance — appointed from the org chart by the accountable executive as an attested grant, recertified quarterly, with a named deputy. The advisor recommends but **never signs** ([ADR-0011](docs/adr/0011-notary-authority-is-client-side.md)). |
| **Agent Builder** | The product area where agents are built — and building and governing are the same motion: plain-language request → compiled manifest → notary ruling per scope → signature → receipts (the Signet Notary flow). What the Governance service surfaces, and it sits before the **Agent Roster** — the inventory of what the Builder has issued (Matt, 2026-08: renamed from "Governance / Notary"). |
| **Agent Manifest** | The complete, runtime-agnostic definition of one agent: purpose, persona, instructions, tools, scopes, prohibited actions, owner, approvers. Manifests are exported to whatever runtime the client uses via adapters ([ADR-0003](docs/adr/0003-runtime-agnostic-agent-manifests.md)). |
| **Persona** | The engineered character and competence file for an agent (conviction-first, drift-aware), generated by the Agent service. |
| **Attestation** | A signed approval record binding an agent action or issuance to a human authority and a governing rule — and to the **exact content hash** of what was approved. The audit trail is a byproduct of doing the work. |
| **Agent Audit Register** | The auditor-readable printout the evidence ledger generates: an executive inventory plus one standardized record per agent, opening with the six questions an auditor asks. Structured to evidence EU AI Act + GDPR obligations ([ADR-0010](docs/adr/0010-evidence-packet-is-agent-audit-register.md); spec: [docs/specs/agent-audit-register.md](docs/specs/agent-audit-register.md)). Supersedes "evidence packet" as the name of the org-wide deliverable; a per-agent *evidence packet* remains the record one agent leaves behind. |
| **Stale (approval)** | The state an attestation enters automatically when anything upstream of it changes (a scope, a person, a rule). Stale approvals re-queue for human re-approval; nothing is silently re-blessed ([ADR-0009](docs/adr/0009-adopt-waveforge-patterns.md)). |
| **Runtime** | Where agents execute: Microsoft Copilot, Slack, Hermes, Buzz-style workrooms, or anything else the client already runs. Instinct targets runtimes; it is not one. |
| **Managed Role** | How an agent is sold and delivered: a digital employee with one defined role, plus the adoption layer — shared client+agent+operator channel, coaching, monitoring, and the value ledger ([ADR-0012](docs/adr/0012-managed-role-delivery-model.md), spec: [docs/specs/managed-delivery.md](docs/specs/managed-delivery.md)). Sell a role, not an agent. |
| **Value Ledger** | The agent-maintained log of every completed task with estimated human-time returned — each baseline either *client-confirmed* or flagged *baseline needed*; rolls up into the Friday weekly value report, reviewed at the Weekly Operating Review. Ledger estimates, never audited savings (never-invent-a-number). |
| **Workroom** | A shared space where humans and governed agents execute an intervention together. |
| **Throughput** | The measure the whole system optimizes. Home shows it; the constraint explains it; interventions move it. |

## Terms we retired

- **Tier 1/2/3/4** offer language — marketing scaffolding around the old company name; offers are now named by what they are ([ADR-0004](docs/adr/0004-retire-tier-language.md)).
- **Company Brain / second brain** — split into Company Model + Memory.
- **Call Module** — now the Diagnostic Session inside the Diagnostic.
- All other legacy names: see the [Component Register](docs/components/README.md).
