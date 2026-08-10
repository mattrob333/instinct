# 02 — System Flow

The canonical end-to-end flow. This is the spine document: every service exists to power a stage
here, and every stage names what it consumes and produces. Vocabulary per [CONTEXT.md](../CONTEXT.md).

**Design constraint over the whole flow:** a trained salesperson in the advisor network must be
able to run stages 1–5 without an expert in the room. The product carries the expertise.

**Two lifecycles, one seam ([ADR-0015](adr/0015-dashboard-ia-engagement-vs-workspace.md)):**
stages 1–5 are the **Engagement** — a per-prospect funnel that runs once and ends at the paid
diagnostic; stages 6–8 are the **Workspace** — the per-client place the retainer buys. The
seam is conversion: the engagement's captured model seeds the workspace (no second discovery
call), and the engagement itself archives in as the Audit Register's first entry.

```mermaid
flowchart TB
    S1[1 · Intake] --> S2[2 · Research]
    S2 --> S3[3 · Diagnostic Session]
    S3 --> S4[4 · Org Audit]
    S4 --> S5[5 · Constraint & Prescription]
    S5 --> S6[6 · Agent Build]
    S6 --> S7[7 · Deploy]
    S7 --> S8[8 · Operate & Improve]
    S8 -->|weekly review updates the model| S5
```

## Stage 1 — Intake

The advisor enters the client: company name, URL, business description, contact, engagement type.
Works for a new prospect or an existing client.

**Produces:** a workspace. **Service:** the shell.

## Stage 2 — Research (pre-call, automated)

A thorough public-data investigation, done before any call:

- **Draft business model canvas** — the client's BMC assembled as best as public data allows
- **Assumed value chain** — how value appears to flow through the company
- **Competitor set** — direct competitors and nearest peers in their market, plus one or two
  category leaders to serve as the **best-in-class comparison**
- **Call questions** — generated from what the research *couldn't* establish: each question
  targets a low-confidence claim or a suspected BIC delta

Every claim enters as a fact record with source URL, confidence, and `lifecycle: unverified`.
Nothing is truth until the call verifies it — which makes the research brief the intake process of
the Company Model, not a throwaway prep doc.

**Produces:** the Research Brief. **Services:** Research → Memory.
**Depth:** [specs/diagnostic.md](specs/diagnostic.md) (research checklist, brief schema).

## Stage 3 — Diagnostic Session (the guided call)

The advisor shares a business model canvas graphic and walks it section by section. For each
section: show what best-in-class does, ask the generated questions, capture answers as facts,
confirm or reject the unverified pre-call claims (both kept — a rejected public claim is itself
intelligence), and score the **delta** 0–3.

Woven through the same call, **value chain capture**: questions engineered to draw out how value
actually moves through the company, so the transcript yields a detailed value-chain map.

What this stage delivers even before any prescription — the map of the business:

- how they operate
- how they provide value to customers
- what their market and competition are doing
- where they sit competitively in that market

**Produces:** verified facts, per-section deltas, the value chain, a constraint signal per flagged
section. **Services:** Session → Model/Memory.
**Depth:** [specs/diagnostic.md](specs/diagnostic.md) (three-lane layout, per-section loop, close).

## Stage 4 — Org Audit (mandatory)

Roster and reporting lines → org chart → per-person audit: what is their role, what
responsibilities does the role carry, what tasks fall under each responsibility.

Mandatory in every engagement ([ADR-0002](adr/0002-org-audit-mandatory.md)): a constraint
diagnosis without the people map is guesswork, and no agent can be governed without knowing whose
authority it acts under. Packaging may stage the depth — leadership-level here, person-by-person
in a full mapping engagement — but the stage never gets skipped.

**Produces:** the people map; the Authority Baseline (who may approve what); strain signals (where
hiring, overload, or key-person risk concentrates). **Services:** Organization → Model.

## Stage 5 — Constraint & Prescription

Gap analysis reads everything captured so far — business deltas, value chain, people map, systems
— and computes where the constraint on throughput sits. Each BIC section carries a pre-encoded
*throughput link* (what a gap here implies about the constraint), so the hypothesis is computed,
not vibes; the advisor and client confirm it together, on screen. That agreement is the client's
first decision record.

The prescription follows: which interventions attack the constraint. An agent is one intervention
type — so are a process change, a role clarification, a measure, an integration. The system's
commercial purpose is to sell AI automations, and the discipline that makes those automations
worth buying is exactly this stage: **map first, prescribe second.**

**Produces:** the constraint (agreed, recorded), the ranked intervention plan, the engagement
report and follow-up. **Services:** Gap → Priorities.

## Stage 6 — Agent Build

For each prescribed agent:

1. **Persona** — the Agent service (Personasmith lineage) writes the persona and instruction
   files (`AGENTS.md`-style artifacts), tuned to the business *and* the human the agent serves
2. **Tools & scopes** — the System Catalog supplies what software the company actually runs and
   which scopes exist; the manifest composes task × authority × capabilities
3. **Governance** — the owner and approvers are drawn from the Authority Baseline; approvals are
   signed as attestations; prohibited actions are explicit

**Produces:** governed, runtime-agnostic agent manifests. **Services:** Agent + Capability +
Governance.

## Stage 7 — Deploy (runtime-agnostic)

Manifests export through per-runtime adapters to whatever the client already uses — Microsoft
Copilot, Slack, Hermes Agent, a Buzz-style workroom, or anything else
([ADR-0003](adr/0003-runtime-agnostic-agent-manifests.md)). Buzz remains a strong substrate and a
likely reference adapter, but Instinct does not depend on it.

**Produces:** running agents on the client's stack, each traceable to its manifest and approvals.

## Stage 8 — Operate & Improve (the retainer)

Four permanent mechanisms:

- **The Pulse** ([ADR-0015](adr/0015-dashboard-ia-engagement-vs-workspace.md)) — the
  workspace's front door and its continuous mechanism: intake streams in from three feed
  registries (the System Catalog, the watch feeds installed from the Watering Holes Map,
  and the org's own rituals); every event is classified against the frameworks, written to
  the model, and judged against one question — does it move the constraint? Most events
  update the map and wait. The few that do become governed tickets: RACI-routed, scope-bound,
  gated, delivered where people already work (Slack today), with approvals only ever in-app
  and attestations written as exhaust. When the constraint moves, the plan re-sequences.
  Demo v5.8 stop 06 is the reference rendering.
- **Weekly Operating Review** — the alignment meeting: client team plus advisor, a structured
  question set, transcript fed into Memory. Adjustments propagate to agents, responsibilities,
  and tasks; the constraint is confirmed or replaced; stale facts get resolved. This ritual is
  what keeps the model alive — and it *is* the retainer.
- **The Strategist** — the resident AI: answers questions, ingests transcripts, and proactively
  runs the framework library against current initiatives, producing board- and CEO-grade strategy
  reports on demand. Its outputs filter down the org chart as tasks — the forward-deployed
  strategy layer.
- **Home** — the *practice-level* view (ADR-0015): the advisor's portfolio of companies —
  stage, current constraint, signals, and what's waiting on them (open approvals, upcoming
  reviews). Per-company at-a-glance state lives on that company's Pulse.

**Produces:** an operating model that stays true, and the evidence that throughput moved.
**Services:** Maintenance + Framework/Strategist + Collaboration.

## What each stage leaves behind

| Stage | Durable artifact |
|---|---|
| Research | Research Brief (sourced, confidence-scored) |
| Session | Populated canvas, deltas, value chain, first facts with provenance |
| Org Audit | People map, Authority Baseline |
| Constraint | Decision record: the agreed constraint + intervention plan |
| Build | Agent manifests (portable IP) |
| Deploy | Adapter configs per runtime |
| Operate | Review history, throughput series, updated model — the compounding asset |

Plus the seam itself: **conversion** (engagement → workspace) leaves the Audit Register's
entry #001 — the captured model's provenance, who said what on the diagnostic call, when
(ADR-0015). The audit story starts on day zero.
