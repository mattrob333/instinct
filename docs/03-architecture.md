# 03 — Architecture

Three levels, kept strictly apart:

- **Instinct** — the product. One name, one workspace. The customer sees only this.
- **Services** — what the platform is made of. Internal names; never reach the UI.
- **Repos** — where code currently lives. History, not architecture: a repo may hold several
  services, a service may span repos. See [source-repos.md](source-repos.md).

## Services

The [Component Register](components/README.md) is the canonical table (service → what it does →
what the user sees → repo → status). Summary, with the flow stages each powers:

| Service | Powers stage | Surface |
|---|---|---|
| Research | 2 | inside Diagnostic |
| Session | 3 | Diagnostic |
| Organization | 4 | People |
| Capability (System Catalog) | 4, 6 | Systems |
| Model | all | Company Model |
| Memory (truth maintenance) | all | Memory |
| Framework (+ Strategist) | 5, 8 | Frameworks, and everywhere the Strategist speaks |
| Gap | 5 | Priorities |
| Agent (personas, manifests) | 6 | Agents |
| Governance | 6, 7, 8 | Governance |
| Collaboration | 7, 8 | Workrooms |
| Maintenance | 8 | Memory |

Two structural decisions shape this table: Gap is first-class
([ADR-0005](adr/0005-gap-analysis-first-class.md)); Model and Memory are split
([ADR-0006](adr/0006-model-memory-split.md)).

## How the services feed each other

```mermaid
graph TB
    RES[Research] -->|unverified facts| MEM
    SES[Session] -->|verified facts, deltas,<br/>value chain| MODEL
    ORG[Organization] -->|people map,<br/>Authority Baseline| MODEL
    CAP[Capability<br/>System Catalog] -->|systems, scopes,<br/>owners| MODEL
    MODEL[(Company Model)] <-->|reads/writes<br/>typed variables| FW[Framework + Strategist]
    MODEL --> GAP[Gap]
    FW -->|throughput links,<br/>framework outputs| GAP
    GAP -->|prescription| AGT[Agent]
    ORG -->|authority| GOV[Governance]
    CAP -->|scopes| AGT
    MODEL -->|rule packs, compliance docs,<br/>compile citations| GOV
    GOV -->|issuance trail,<br/>attestations| MODEL
    AGT -->|manifest| GOV
    GOV -->|attested manifest| DEP[Runtime adapters<br/>Copilot · Slack · Hermes · Buzz]
    DEP --> COL[Collaboration / Workrooms]
    COL -->|decisions, artifacts,<br/>review transcripts| MAINT[Maintenance]
    MAINT -->|reviewed knowledge,<br/>staleness, conflicts| MEM[Memory]
    MEM --> MODEL

    style MODEL fill:#1a365d,stroke:#63b3ed,color:#fff
    style GOV fill:#553c0e,stroke:#f6e05e,color:#fff
    style GAP fill:#22543d,stroke:#68d391,color:#fff
```

How to read it:

- **The Company Model is the center of gravity.** Every service writes to it, reads from it, or
  governs writes to it. This is the ontology — the Palantir analog.
- **The Diagnostic is the only door in for a new client.** No cold start: the BIC template
  provides structure before any client data exists.
- **Governance sits between every manifest and every runtime.** No agent reaches a client system
  without an attested manifest tracing to a human authority and a rule — and **the Company Model
  is Signet's memory**: rule packs and compliance documents are model records kept fresh by
  Memory, and the whole issuance trail writes back as model records
  (see [components/signet.md](components/signet.md), "The Company Model binding").
- **The loop closes through Maintenance.** Review transcripts and workroom outputs re-enter as
  reviewed knowledge; without that edge the model decays and the retainer dies.

## Domain model

Build order matters more than completeness ([ADR-0007](adr/0007-prototype-before-infrastructure.md)):

- **Foundation objects** (exist early; everything depends on them): Company, Person, Role, Team,
  Fact, Source, Relationship, Decision, Domain, Owner, Framework, Framework variable, Artifact.
- **Operating objects** (beyond diagnosis): Responsibility, Task, Process, System, Capability,
  Constraint, Measure, Initiative, Experiment, Workroom.
- **Governance objects** (when the approval experience is being tested): Authority grant, Rule,
  Scope, Agent manifest, Approval request, Attestation, Exception, Evidence packet.

Data principles (full record standard in [specs/company-model.md](specs/company-model.md)):

1. Append-only where history matters; current state is a view over events and lifecycle.
2. Every material record has provenance; inferred stays visibly distinct from verified.
3. Every material domain has a human owner; every volatile record has a review date.
4. Relationships are first-class, not hidden in text.
5. Frameworks read and write typed variables — downstream reads variables, not documents.
6. Sensitivity is labeled and enforced.

## Deployment posture

- **The shell is `advisor-os`** — the one codebase that becomes Instinct; harvested parts land
  there with source citations ([ADR-0008](adr/0008-instinct-repo-is-docs-only.md)).
- **Seed-data first** — the app is seed-driven so it doubles as the demo; the backend replaces the
  seed store when a phase requires it, not before ([ADR-0007](adr/0007-prototype-before-infrastructure.md)).
- **Runtimes are adapter targets, never the foundation**
  ([ADR-0003](adr/0003-runtime-agnostic-agent-manifests.md)).
- **Phase-2+ build specs follow the four-layer method** — Surface → Orchestration → Harness →
  Model, latency budget on every AI call, evals per job class
  ([ADR-0009](adr/0009-adopt-waveforge-patterns.md)).

## Open architecture questions

Carried honestly rather than papered over — these get resolved by phase, mostly in the prototype:

- Model vs Memory in the UI: two areas, or one area with queues? (prototype test)
- One constraint per company, or one per operating unit in complex orgs?
- Strategist naming and how proactive it should be before it annoys rather than helps
- Which runtime adapter ships first (client demand decides)
- Where the Gap service's code lives, and who owns it — flagged in the
  [register](components/README.md) as the most consequential unowned piece
