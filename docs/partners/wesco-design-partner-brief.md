# Wesco — design-partner brief

**Status:** working strategy doc · 2026-08-05 · compiled from Matt's three calls with Ryan
Lougheed (IAM lead) + Wesco's SOC 2/controls team, then stress-tested in an adversarial
session (Fable × Opus 5). **Wesco is a real company** — nothing here is invented beyond
Matt's own call notes, and Wesco never appears in demo material (fictional-company rule).

> **Update 2026-08-11:** the boss-demo build plan from the latest Ryan call lives in
> [wesco-demo-build-plan.md](wesco-demo-build-plan.md) — it supersedes §3's ranked order
> where they conflict.

**The standing test question to design against:** *"If your auditor asked tomorrow for
evidence that an AI agent acted within its approved scope, could you produce it within
48 hours?"*

---

## 1 · The frame that wins the room

Wesco asked for "agent scope capped at the creator's own access." That request is the
opening, because it's under-specified in a way that flatters them to point out:

> **An agent is a delegation of somebody's authority. Wesco can enumerate grants. Wesco
> cannot enumerate authority.** So no one there can say whether a given delegation was
> legitimate — only whether it was technically possible.

> **Your most dangerous agent will be built by your most privileged employee.** Capping at
> the creator's access is a ceiling, not a control. Entitlements are what someone *can*
> touch; duties are what they're *supposed* to touch. Agents should be compiled from
> duties — and only a duty model can produce a scope *smaller* than the entitlement
> ceiling. Entra and Saviynt are entitlement systems by construction; this isn't their
> data model, not their roadmap gap.

This takes the responsibility graph from "ambitious adjacent product" to **the minimum
data required to make Wesco's own stated requirement work**.

Supporting lines (quotable):

- "Entra gives an agent an identity. Saviynt gives it entitlements. Neither can tell your
  auditor *why* this agent was allowed to do that thing on that day — because neither
  knows what any human at Wesco is responsible for."
- "Saviynt tests separation of duties at grant time. Agents violate it at two in the
  morning, by doing two things they were each separately allowed to do."
- "Point-in-time testing gives you a sample. An agent gives you a population. You can't
  sample your way to assurance over something that acts a thousand times a day."
- "Leavers are easy — everyone builds that. **Movers are where controls die.** When someone
  changes roles, their agents keep the old authority, and no system at Wesco will notice."
- Build-vs-buy, said cheerfully: "Everything Microsoft ships makes us more useful — every
  identity they mint is another row somebody has to explain to an auditor. We're not
  competing with the registry. We're competing with the spreadsheet your SOX team will
  otherwise build to reconcile it."
- Continuity: "If we disappear, your ledger still verifies. Open format, your tenant,
  your keys."
- Scope-creep inoculation (say unprompted): "This is not an org-wide responsibility
  audit. We seed from your Saviynt and Entra data and model duties just-in-time, per
  agent request, starting with SOX apps, ServiceNow and Oracle. The graph grows one agent
  at a time."

## 2 · Coverage — honest claims only

| Wesco ask | Status | What we actually say (corrections applied) |
|---|---|---|
| Named human ownership per agent | **Have** | Manifests + roster + register name business owner, technical owner, overseer. Bonus invariant: an agent with no owner has no configuration — nothing compiles until a person requests it (also the orphaned-agent answer: owner leaves ⇒ staleness cascade, roster shows it ownerless). |
| Scope capped at creator's access | **Have — and exceed** | Compile-from-holdings + auto-trim is the core mechanic. The exceed: duty-compiled scope comes out *smaller* than the entitlement ceiling (privileged-creator demo, build item 2). Note: auto-trim is itself an automated control — logged, deterministic, independently re-derivable; say so before they ask. |
| App-owner approval gates | **Partial** | Escalation to the approver the rule names exists (P-2.3). Must confirm the named approver *is* the System Catalog app owner, and handle delegation, unavailability, approval expiry/re-approval before showing enterprise buyers. |
| Runtime SoD | **Gap → build item 3** | Issuance-time SoD exists (requester ≠ notary; dual control). Sequence-over-time SoD (draft-but-never-approve) not yet demonstrated — build it on the AP seed. |
| Lifecycle tied to HR offboarding | **Mechanism have, wiring not** | Staleness invalidation generalizes it (any upstream change re-queues dependent attestations — including **mover** events, our unique strength). Honesty: staleness ≠ revocation — we mark stale, cascade, open a revocation task; we do not yet revoke in Entra. Name a time-to-revoke SLA. ServiceNow is an event source to wire. |
| DLP guardrails | **Do not say "DLP"** | We have field-level scope narrowing + prohibited-action lists. Purview remains the DLP engine; we consume its verdicts. |
| Full audit trails | **Have (ours) / cite (theirs)** | Our ledger is append-only and hash-chained; source-system logs are *referenced* today, ingested when wired. Lead with never-invent-a-number: rows the ledger can't prove render as gaps. |
| Demo 1: request → IAM issues | **Have — show their flow first, exactly as asked** | Then the improvement: auto-trim removes low-value tickets so Ryan's queue holds only decisions that matter. (Never tell an IAM lead his team's work is unnecessary.) |
| Demo 2: agent blocked, logged | **Have as policy-decision record** | The P-4.1 refusal receipt. Honesty: a refusal is a PDP record; a *block* needs a PEP. State the enforcement architecture: Signet is the authoritative record of approved authority + a detective/attestation control; preventive enforcement rides their existing PEPs (Entra CA, Purview, connector policy), which we configure and reconcile against. Volunteer this before they extract it. |
| Compliance-level tags on people | **Native fit — build item 6** | Their SOC teammate's unprompted idea = our Authority Baseline. Ship it and credit them by name on the call. |
| Effective-access union pane | **Reframe — build item 9** | We have zero integrations; Microsoft owns two of three sources. Don't sell the union. Sell **"did vs. approved"** — and build the *blind-spot map*: reach by source with greyed-out UNKNOWNs. "The grey is not our gap; it's yours, and it's why this category exists." |
| Audit packet in 48 hours | **Have — the closing moment** | The Audit Register is generated, not assembled. Relabel sections from EU-AI-Act framing to **COSO / SOC 2 CC6–CC8** for this room. Add export timestamp + "generated in N seconds." One exception stays visible on purpose. |
| SOC 1 Type 2 (our posture) | **Deployment-model lever** | See §4. |

Meta-control question they will ask: *"who tests the control that computes your control
verdicts?"* — verdicts are deterministic functions of ledger facts; the function is
versioned and hash-referenced; facts re-derivable; the auditor tests the derivation once.

## 3 · Build list for the Wesco call (ranked)

1. **Enterprise AP/SOX Signet seed** — the *original* Signet cast (AP/invoice matching,
   dual-control on banking fields) is SOX-flavored out of the box; we keep two seeds
   (Driftline for Instinct, AP/finance for Wesco). A coffee roaster in a SOX room costs
   credibility. Do first; items 3 lands on this seed.
2. **Privileged-creator demo** — same plain-language request from an admin; compiled
   scope comes out *smaller* than the entitlement ceiling. The single best
   anti-Entra/Saviynt moment; cheap on top of the compiler.
3. **Runtime SoD rule** on the AP seed — each action permitted, the sequence not.
4. **One real read-only integration** — an actual Entra Graph pull (service principals /
   app registrations from our own tenant) rendered into the register. Converts
   "architecture" into "we have touched this stack." If achievable pre-call, jumps to #2.
5. **Mover/leaver event with stale cascade** — ServiceNow event → cascade → revocation
   task, with the honest revoke-vs-request distinction.
6. **Compliance-level tags on human profiles** — mid as a feature, top-tier as a
   design-partner signal ("you suggested this on call two; here it is").
7. **Export timestamp + "generated in N s" + COSO/SOC 2 CC section relabel** on the
   register.
8. **"Verify this chain" button + tamper demo** — let their SOC person mutate a record
   and watch verification fail. Recompute beats assertion; also patches the
   client-side-notary durability question (chain anchored to customer-controlled WORM
   storage, signing key in *their* KMS, independent verifier — architecture note).
9. **Blind-spot map** (effective access by source, greys visible) — never fake a union.
10. **Reconciliation exception report** — agents observed acting outside the approved
    manifest; the detective control with real value at zero preventive enforcement; the
    concrete answer to "between test dates."
11. **Auditor working-paper export** — control narrative, frequency, owner, evidence
    population, sample selection. The register is the inventory; auditors consume
    narratives and populations.
12. **Notary onboarding/assignment flow** — needed eventually (Matt has flagged it);
    no narrative payoff in a 45-minute call; last.

**Not a build but required:** a one-page PDP/PEP architecture diagram — what enforces
what, phase 1 vs roadmap. We don't survive their security review without it.

## 4 · Vendor posture & the design-partner structure

- **Read the SOC 1 Type 2 ask correctly:** they're modelling this as ICFR-relevant —
  a compliment and a trap.
- **The lever is deployment model, not paperwork:** tenant-resident deployment (their
  tenant, no vendor data access, notary authority already client-side by ADR-0011)
  generally takes us out of service-organization territory — "we need your SOC 1"
  becomes "we need our own control narrative," a problem they know how to solve.
  Confirm with their audit counsel; put the lever on the table.
- **Dates, not intentions:** SOC 2 Type 1 before production use; Type 2 covering the
  pilot period; the pilot generates the evidence.
- **Their real fear is key-person continuity:** source-code escrow, open self-verifiable
  ledger format, runtime-agnostic manifests they can export without us, perpetual
  license on vendor failure. "If we disappear, your evidence still verifies."
- **Pilot scope so failure is survivable:** shadow mode, read-only/non-production,
  corroborative (not sole-source) SOX evidence, one agent class in one application,
  written exit criteria. **Charge for it** — a free pilot has no internal owner; price
  against what a paused Copilot Studio rollout costs per quarter.
- Say the quiet part ourselves: "You should not make us a dependency. Make us an
  experiment against an active blocker, with an exit that leaves you better off either
  way."

## 5 · Demo-script beats (45 min)

0. **Cold open:** repeat their 48-hour question, don't answer it — "we'll do it live at
   the end, stopwatch on, on an agent and date range you pick." Counter-question: "If
   your auditor asked tomorrow about a Copilot Studio agent — who would you call, and
   what would they hand over?" Let them narrate the gap. Reconstruction is not evidence.
1. **Frame:** the delegation one-liner. "We're not a control plane. We're the evidence
   layer that makes yours auditable."
2. **Their Demo 1, exactly as requested** — employee requests, protected scope escalates,
   app owner approves, IAM issues. Their flow, unchanged.
3. **The twist:** re-run as a privileged admin — compiled scope smaller than the ceiling.
   Then auto-trim clearing Ryan's ticket queue.
4. **Their Demo 2 + the sequence case:** refusal receipt on chain (one honest PDP/PEP
   sentence), then the SoD case on the AP seed — "two in the morning, two allowed
   actions, one broken control."
5. **Mover and leaver:** event → stale cascade → revocation task. Explicit about revoke
   vs request. The mover line is where they lean in.
6. **Blind-spot map:** reach by source, greys visible. "The grey isn't our gap."
7. **The 48-hour moment:** they pick agent + window; stopwatch; generate; export. "There
   is one control exception in this packet — tell me if you can find it." Let them find
   it: flagged, owned, dated, explained. SOC person gets the tamper demo. Land it:
   *"You asked for 48 hours. A report where everything passes is a report nobody
   believes — so here's one that fails honestly, in ninety seconds."*
8. **The honesty slide, unprompted:** no real integrations yet; runtime enforcement is
   demo-level; no SOC 2 yet; scope-narrowing, not DLP. Volunteering gaps buys every
   claim we did make.
9. **The ask:** scope, tenant-resident deployment, dated compliance roadmap, escrow and
   continuity terms, price, written exit criteria.

Throughout: the compliance-tags screen with their SOC teammate credited by name.
Nothing signals "design partner" like watching your own idea ship.

## 6 · Decisions needed from Matt

1. Confirm the two-demos status against his latest notes (inventory flagged them
   "likely need to build both" — per §2 both exist in demo form with the corrections).
2. Approve the two-seed approach (Driftline + enterprise AP cast) and the ranked build
   order above — especially whether #4 (real Entra read) is feasible before the next
   Wesco call.
3. Tenant-resident deployment as the phase-1 posture (it changes the SOC 1 conversation).
4. Whether to pull exact Fireflies quotes (esp. the SOC teammate's profile-tagging
   suggestion, verbatim, with their name) to use on the call.
