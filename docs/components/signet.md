# Signet (alt: Notary)

> **Service:** Governance · **User sees:** Agent Builder · **Repo:** Signet Notary prototype · **Status:** spec v0.2 + prototype
> Written in pre-Instinct vocabulary — see the [Component Register](README.md) for current names.

**Role in system:** the attested human-in-the-loop primitive — the trust layer that makes governed agents sellable.

- **Concept:** a rule-aware agent walks a human through a compliance/approval workflow; each approval logs a signed attestation against the governing rule; the audit trail is a *byproduct* of doing the work
- **Spec v0.2:** rule packs, three-outcome gate triage, signed hash-chained attestation records, authority model, evidence packet export; SOC 2 starter library (access provisioning, change management, quarterly recert, privileged/break-glass) written from the auditor-evidence lens
- **Notary model:** any person with approval authority over another; notaries authenticate, get channel access + approval grants; stylized signing control so signing feels like signing
- **Demo flow:** requester asks for an agent → channel agent proposes a manifest (instructions/tools/scopes) → notary trims via checkboxes → signs → manifest issued to requester's DMs
- **Surface:** A2UI catalog-whitelisted components tied to authenticated login; Buzz/Cabinet evaluated as substrate; Claude Design Notary prototype exists
- **Ambition:** public recognition for the idea + a sellable proprietary asset (~8 figures target)

**Consumes:** Authority Baseline, rule packs, System Catalog scopes. **Produces:** attestation records, evidence packets, write-authority for brain mutations.

## The Notary flow — mechanics from the Claude Design prototype (reviewed 2026-08)

The working prototype (HTML export in Matt's files, `Signet_Notary.html`; demo cast: an AP
supervisor as requester, an IAM lead as notary) settles how issuance actually behaves. These are
binding for the Governance service:

1. **Requesting an agent is a conversation.** A team member asks the Notary AI in a workspace
   channel; the AI reads the rule pack, the requester's role, responsibilities, tasks, and
   holdings, and **compiles** a proposed manifest — instructions, tools, scopes.
2. **Every compiled line carries a citation.** Each instruction and scope in the proposal shows
   the source it was derived from. In Instinct those citations point at **Company Model record
   IDs** — a responsibility, a task, a System Catalog capability, a rule — never at loose prose.
3. **The requester's entitlements are the ceiling.** A scope the requester doesn't hold is
   auto-trimmed from the proposal before the notary ever sees it, with the trim shown and
   explained. Agents inherit downward; they never escalate by default.
4. **Three outcomes per scope, not per request: Keep / Narrow / Deny.** Narrowing goes to field
   level (the prototype narrows a vendor-record scope to a field subset, with the rule pack
   blocking banking fields from single-approver grants). Escalations (▲) route scopes that need
   a second approver.
5. **The issued manifest records what was removed, and why** — each removal with its reason and
   governing rule — plus an expiry. Signing binds to the manifest hash; the attestation appends
   to the evidence ledger.
6. **Runtime refusals are receipts.** When an agent attempts something outside its manifest, the
   block itself is a ledger event: *attempted X — refused at attestation #n, under rule R-m*.
   Governance is visible at runtime, not only at issuance.

## The Company Model binding (Matt, 2026-08)

Signet does not own a private document store — **the Company Model is Signet's memory**:

- **Compliance documents and rule packs are model records**, ingested with provenance like any
  other source, surfaced under Governance, kept fresh by Memory. A rule pack that goes stale in
  Memory stales every attestation citing it — the ADR-0009 mechanic extends to the rules
  themselves.
- **The whole pre-issuance trail is appended to the model:** the request conversation, the
  compile citations, the proposal, the delta between proposed and issued, the ruling, the
  attestation. An agent's existence is explainable end-to-end from model records.
- **Compile inputs come from the model:** role, responsibilities, tasks (Organization service),
  holdings and capabilities (Capability service), rules (Governance). The task × holdings ×
  capabilities join runs against the model, not against a side database.

## Operating model (confirmed by Matt, 2026-08 — ADR-0011)

Three roles, three surfaces, one chain of authority — all client-side except oversight:

- **Requester** — any employee. Plain-language chat surface; never sees a scope or a form. The
  compiler builds the proposal from *their* role, tasks and holdings — which is why the org
  audit (ADR-0002) and System Catalog are hard prerequisites: **no audit, no self-serve
  requests**. Status states: compiling → queued → ruled → signed / denied, plus receipts when
  their agent is refused at runtime.
- **Notary** — the client-side responsible party, appointed from the org chart by the
  accountable executive as an attested grant, with quarterly recertification and a named
  deputy. Rules per scope (keep / narrow / deny), signs, handles stale re-approvals.
- **Advisor** — portfolio-level oversight: recommends rulings, drafts rule-pack updates,
  coaches the notary at the weekly review. **Never signs** (ADR-0011) — signature is client
  authority; the advisor's product is judgment.

Rulings happen at issuance (per manifest), not per action; runtime enforcement is automatic; so
the notary does not become the company's constraint. Separation of duties: requester ≠ notary on
their own request; protected scopes need the second approver the rule names.

## The channel is the app (Matt, 2026-08)

The requester surface is not a separate application — it is **one shared channel per company**
(`#agent-requests` in the demo). Everyone in the company is a member; the compiler and the
notary work in the open:

- **Anyone requests in plain language, in the channel.** Because identity comes from being
  signed in, a request automatically carries *who asked* — and the compiler derives scopes from
  **that person's** holdings (the requester-ceiling rule above). No form, no intake app: the
  message is the request.
- **The compile happens in-thread.** The proposal, its citations, and the trim list post back
  into the same thread, visible to the whole company.
- **The notary signs in the same channel.** When the notary is signed in, they rule and sign
  where the request lives; the thread becomes the issuance record.
- **Visibility is the adoption engine.** Teammates see teammates requesting agents; bosses see
  usage without asking for a report; the advisor observes everything without being able to sign
  any of it. A public square creates the "what else can it do?" moment (managed-delivery
  spec §2) at company scale.
- **The channel doubles as the record of account.** Every request, compile, ruling, and
  signature is already a ledger event (the backend's evidence ledger); the channel is the
  human-readable face of the same chain — the shared-source-of-truth rule applied to
  governance itself.
- **The Agent Roster's "request an agent" box is a composer for this channel**, not a second
  path — it posts into `#agent-requests` so the record stays in one place.

Surface requirement that falls out of this: the app must always show **who is signed in and in
which role** (requester / notary / advisor-observer), and every message carries its author's
name and role — otherwise the record-of-account claim fails at the UI.

## Setup prerequisites — activation is a paid milestone

Before any agent can be issued, Governance needs its own setup step, and it is sold as part of
the agent-program upgrade (triggered by the first agent prescription from the constraint queue):
(1) **appoint the notary** — assigned from the org chart with an attested grant;
(2) **attach the governing corpus** — the compliance documents, rule packs, frameworks, and SOPs
the agent compiler draws from, each ingested into the Company Model with provenance.
No notary + no corpus ⇒ no issuance.

Surface naming (Matt, 2026-08): the user-facing surface of this service is the **Agent Builder** —
where agents are built *is* where they are governed, one motion — and the **Agents** area is the
catalog of what the Builder has issued. The demo embeds the real Signet Notary dashboard (queue,
per-scope rulings, conversation thread, delta view) as the Agent Builder stop.

The service's auditor-facing output is the **Agent Audit Register**
([ADR-0010](../adr/0010-evidence-packet-is-agent-audit-register.md), spec in
[agent-audit-register.md](../specs/agent-audit-register.md)): executive inventory + one
standardized record per agent, generated from the evidence ledger.

## Spec v0.3 candidate: approval staleness invalidation

Harvested from Waveforge ([ADR-0009](../adr/0009-adopt-waveforge-patterns.md), item 1). v0.2 has
signed, hash-chained attestation records — but nothing that *invalidates* an attestation when the
world changes under it. The mechanic to add:

- An approval binds to the **exact content hash** of what was approved: the manifest text, the
  scopes it requests, and the Authority Baseline entries it draws its authority from.
- When any upstream input changes — a scope widened, a person leaving, a responsibility
  reassigned, a rule pack updated — every dependent attestation is automatically marked
  **`stale`** and re-queues for human re-approval. Nothing is silently re-blessed.
- Staleness is an event in the append-only record, so the evidence packet shows not just that an
  agent was approved, but that its approval was *kept current* — which is the claim an auditor
  actually cares about.

This is what makes "governed agents" credible over time rather than only at issuance. Per
ADR-0009, it must be in the spec before agents are issued to real clients (roadmap Phase 5).
