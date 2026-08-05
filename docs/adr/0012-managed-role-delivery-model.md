# ADR-0012: Agents are delivered as managed roles with an adoption layer

**Status:** accepted (2026-08) · **Decider:** Matt (adopted from the managed-agent operator
playbook — Corey Ganim's write-up of Phil Goodwin's model; see
[docs/specs/managed-delivery.md](../specs/managed-delivery.md) for sources)

## Decision
The Agent Program is sold and delivered as a **managed role**, not an installed tool:
one clearly defined digital employee (job description = manifest, knowledge = company model +
corpus, approval gates = notary, monitoring = evidence ledger) **plus the adoption layer** —
a shared operator+client+agent channel, observable coaching, a client-confirmed **value
ledger** with a weekly value report, and a monthly workflow review. In our stack the shared
channel is **Slack** (or the Workroom), not Telegram — the mechanism, not the venue, is the
decision.

## Context
The playbook's hard-won lesson matches our own thesis: **a working agent doesn't create
adoption.** Install-and-leave engagements die because clients don't know what to delegate or
how to talk to an agent; the management layer — coaching, monitoring, repairs, proof — is the
larger part of what's being paid for. This is why the retainer renews: the Weekly Operating
Review was already our ritual; the value ledger gives that ritual a proof artifact.

## Consequences
- **Sell a role, not an agent.** One painful category of work first; deepen the role before
  adding a second agent. The first workflow is engineered for the "light-bulb moment" — a real
  task the owner already hates, done end to end.
- **The shared channel is part of the manifest's world**: client + agent + operator in one
  channel, so instruction quality is observable and coaching happens in the flow of work.
- **Human-readable sources of truth**: important agent outputs land in shared, inspectable
  artifacts (Sheets, docs in the workspace), never only in agent memory or chat scroll —
  consistent with the plain-language surface rule (ADR-0009).
- **The value ledger obeys never-invent-a-number**: every task logs estimated human-time
  returned with the baseline either *client-confirmed* or flagged *baseline needed*; the
  agent asks when it doesn't know. Estimates are visible and correctable, never asserted.
  The weekly value report is reviewed at the Weekly Operating Review.
- **Pricing matches proof** (business doc): transparent paid pilots at early-adopter pricing,
  raise as fulfillment gets repeatable and value gets provable; never absorb infrastructure
  costs; the pitch is honest about where the offer is.
- The demo's Weekly Review page carries the value-ledger card as the reference rendering.
