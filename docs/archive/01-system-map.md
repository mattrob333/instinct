# 01 — System Map

Every project is a stage or an organ of one pipeline:

**Discover → Structure → Govern → Operate → Maintain**

| Stage | What happens | Component(s) |
|---|---|---|
| **Discover** | Pre-call public research + guided audit call surfaces the constraint and seeds the brain | Call Module, Audit Tool (Tier4flywheel) |
| **Structure** | The business is rendered legible: canvas, value chain, org/responsibility map, system catalog | Super BMC/Atlas, Pedigree, System Catalog |
| **Govern** | Authority is encoded: who may approve what, which scopes agents get, attested approvals | Signet, Authority Baseline, Pedigree scopes |
| **Operate** | Agents are prescribed from gap analysis, built per-person/per-task, and run inside guardrails | Atlas workflows, Personasmith personas, Buzz channels |
| **Maintain** | Live feeds keep the brain true; validation and cadence prevent decay | Fireflies intake, Company Brain standard, weekly operating review |

## The relational graph

```mermaid
graph TB
    subgraph DISCOVER["🔍 DISCOVER — the wedge"]
        RA[Pre-Call Research Agent<br/><i>public AI search: macro, competitors,<br/>communities, reviews</i>]
        CM[Call Module<br/><i>BMC + BIC overlay,<br/>guided delta conversation</i>]
        AT[Audit Tool / Tier4flywheel<br/><i>intake → research → transcript → report</i>]
        RA --> CM
        CM --> AT
    end

    subgraph STRUCTURE["🗺 STRUCTURE — legibility"]
        BRAIN[(Company Brain<br/><i>canonical facts, domains, source links,<br/>lifecycle states, sensitivity labels</i>)]
        BMC[Super BMC / Atlas<br/><i>canvas ontology +<br/>framework workflow engine</i>]
        PED[Pedigree<br/><i>org chart → responsibilities<br/>→ tasks → scopes</i>]
        SC[System Catalog<br/><i>tech stack, MCP servers,<br/>API scopes → human owners</i>]
        VC[Value Chain Analysis]
    end

    subgraph GOVERN["⚖️ GOVERN — the moat"]
        AB[Authority Baseline<br/><i>who approves what,<br/>per-assertion provenance</i>]
        SIG[Signet<br/><i>attested human-in-the-loop:<br/>rule packs, signed approvals,<br/>evidence packets</i>]
        AB --> SIG
    end

    subgraph OPERATE["🤖 OPERATE — the harness"]
        GAP[Gap Analysis<br/><i>BIC delta + constraint<br/>→ agent prescriptions</i>]
        PS[Personasmith / Soulwright<br/><i>conviction-first personas<br/>tuned to business + person</i>]
        BUZZ[Buzz Roundtable<br/><i>channel orchestrator,<br/>humans + agents collaborate</i>]
        AGENTS[Agent Manifests<br/><i>instructions + tools + scopes,<br/>issued per person</i>]
    end

    subgraph MAINTAIN["♻️ MAINTAIN — the retainer"]
        FF[Fireflies Intake<br/><i>weekly meets → reviewed knowledge</i>]
        VAL[Validation & Cadence<br/><i>staleness queue, conflict checks,<br/>broken links, secrets</i>]
        WOR[Weekly Operating Review]
    end

    CM -->|seeds| BRAIN
    AT -->|scored report| GAP
    BMC <-->|reads/writes variables| BRAIN
    PED -->|Authority Baseline| AB
    PED -->|org + tasks| BRAIN
    SC -->|capabilities + scopes| BRAIN
    SC -->|scope inventory| AB
    VC --> BRAIN
    BRAIN --> GAP
    GAP -->|which agents to build| PS
    PS --> AGENTS
    AB -->|task × holdings × capabilities| AGENTS
    SIG -->|attests issuance & actions| AGENTS
    AGENTS --> BUZZ
    BUZZ -->|decisions & artifacts| FF
    FF -->|reviewed knowledge| BRAIN
    VAL --> BRAIN
    WOR -->|throughput check| GAP

    style BRAIN fill:#1a365d,stroke:#63b3ed,color:#fff
    style CM fill:#22543d,stroke:#68d391,color:#fff
    style SIG fill:#553c0e,stroke:#f6e05e,color:#fff
```

## How to read it

- **The Company Brain is the center of gravity.** Everything either writes to it, reads from it, or governs writes to it. This is the ontology — the Palantir analog.
- **The Call Module is the only door in for a new client.** No cold-start: the BIC template provides structure before any client data exists.
- **Signet is the trust layer**, not a feature. It's what lets a regulated or skeptical buyer accept agents at all: every agent traces to a human authority, a rule, and a signed approval.
- **The loop closes at Fireflies → Brain.** Without the maintain stage, the brain becomes "a polished archive of old information" and the retainer dies. The maintain stage IS the retainer.

## Naming map

**Superseded by the [Component Register](../components/README.md)** — the single lookup table for
every service, its customer-facing name, its repo, and what each historical name maps to. Use the
register; this page keeps only what the remap changed structurally:

- **Advisor OS / CompanyOS is not a component.** It's the app shell — that is, Instinct itself.
  Listing it beside Signet and Pedigree is what made this look like eleven tools rather than one
  product built from services.
- **Company Brain was always two jobs.** Structure (entities, facts, relationships) and upkeep
  (staleness, conflicts, intake). They split into the **Model** and **Maintenance** services, and
  into the **Company Model** and **Memory** product areas.
- **Gap analysis is now its own service.** In the graph above it is the hinge
  (`BRAIN → GAP → Personasmith`) and in [04-business-model](04-business-model.md) it is the seam
  between the mapping tier and the harness retainer — but no repo owned it. It surfaces under
  **Priorities**.
- **System Catalog is its own service** (Capability → **Systems**), even though it lives in the
  MiniPedigree repo.
- **Homeslice left the system.** It is a personal Hermes deployment, not a product component.
