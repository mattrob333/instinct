# ADR-0011: Notary authority is client-side; the advisor advises but never signs

**Status:** accepted (2026-08) · **Decider:** Matt (confirmed the proposed operating model)

## Decision
Agent issuance is signed by a **client-side notary** — a responsible party appointed from the
client's own org chart by the accountable executive, recorded as an attested grant with a
recertification cadence. The **advisor recommends rulings, drafts rule-pack updates, and coaches
the notary at the weekly review — and never holds signing authority** on a client workspace.

The employee-facing side follows from the same model: **any employee may request an agent in
plain language**, because the compiler builds the proposal from that requester's role, tasks and
holdings — data that exists only because of the org audit (ADR-0002) and the System Catalog. No
audit, no self-serve requests.

## Context
Up to the diagnostic, Instinct is an advisor-run audit tool. The Agent Builder is the upgrade
delivered to the client, triggered by the first agent prescription from the constraint queue.
Someone must sign. If the advisor holds the pen: the advisor inherits the client's liability,
becomes a serial bottleneck across their whole book, and undercuts the pitch — "your company,
your rules, your signature" is the trust story. The advisor's product is judgment, not authority.

## Consequences
- **Activation is a paid milestone, not a settings page:** (1) appoint the notary (attested
  grant by the accountable executive, quarterly recert, a named deputy for the vacation
  problem); (2) attach the governing corpus (rule packs, SOPs, compliance docs, ingested into
  the company model with provenance). No notary + no corpus ⇒ no issuance
  ([signet.md](../components/signet.md), Setup prerequisites).
- Three roles, three surfaces: requester (plain-language chat), notary (the Signet dashboard),
  advisor (portfolio oversight, recommend-only).
- Separation of duties: requester ≠ notary on their own request; protected scopes require the
  second approver the rule names (e.g. P-2.3).
- Rulings happen at issuance (per manifest), not per action — runtime enforcement is automatic —
  so the notary does not become the company's constraint.
- The demo's Agent Builder stop (v5.1) renders this: activation strip (notary + corpus + gate),
  advisor notes carrying "you advise; you never sign," client view as the requester lens.
