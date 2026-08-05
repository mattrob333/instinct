# ADR-0010: The evidence deliverable is an EU-AI-Act-shaped Agent Audit Register

**Status:** accepted (2026-08) · **Decider:** Matt (requirement + checklist), design pass (structure)

## Decision
The Governance service's auditor-facing output is the **Agent Audit Register**: one executive
inventory for the organization plus **one standardized record per agent**, opening with a
six-question summary page. Its contents are specified in
[docs/specs/agent-audit-register.md](../specs/agent-audit-register.md) and are structured to give
an auditor the principal evidence needed under the EU AI Act (Reg. (EU) 2024/1689 — Article 50
transparency obligations applicable 2 Aug 2026) and GDPR. Whatever the evidence ledger produces
must satisfy that spec.

## Context
Matt supplied the full checklist (2026-08-05) against the new European agent-governance
obligations. The previous "evidence packet" was a control-verdicts table plus an attestation
chain — real evidence, but not a register: no per-agent standardized record, no risk
classification, no transparency or lifecycle sections, no executive inventory. Auditors (and the
enterprise customers of Instinct's clients) ask for the register shape, not a bespoke packet.

## Consequences
- The register is **generated from the evidence ledger**, never assembled by hand — same
  principle as before, bigger surface. Rows the ledger cannot yet prove render as gaps, not as
  invented answers (never-invent-a-number, ADR-0009).
- The register joins three services: **Governance** (attestations, rules, receipts),
  **Organization** (owners, overseers, delegated authority — the "Pedigree" chain Matt named),
  and **Capability** (systems, scopes, credentials). The accountability chain reads: human owner
  → delegated authority → agent action → approval → evidence.
- The demo's Audit Register stop (v5.0) is the reference rendering; the six-question first page
  is mandatory in any future rendering.
- No report guarantees a compliance finding; the register is evidence, and every row must trace
  to a signed record.
