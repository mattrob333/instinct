# Spec — The Company Model & Memory Standard

> **Provenance:** originally the "Company Brain Standard". The standard is current; the name
> split into **Company Model** (structure) + **Memory** (truth maintenance) per
> [ADR-0006](../adr/0006-model-memory-split.md). Vocabulary: [CONTEXT.md](../../CONTEXT.md).

> What makes a company model valuable is the **operating system built around it**, not folders full of markdown files. The product is a maintained company memory that both humans and AI can safely use.

## The eleven requirements

**Structural (one-time setup):**
1. **One canonical home** for every durable fact — no fact lives in two places
2. **Clear domains** — company, customer, offers, sales, operations, finance
3. **Source links** — every claim carries provenance a human or agent can verify
4. **Sensitivity labels** — private data stays protected; labels are enforced, not just declared
5. **Lifecycle states** — current truth ≠ experiments ≠ plans ≠ rejected claims (all kept, all labeled)
6. **Write boundaries** — one agent cannot change another function's rules
7. **Decision records** *(addition)* — first-class type capturing *why* the current truth is current
8. **Owner per domain** *(addition)* — a named human accountable for each domain's truth

**Perpetual (the retainer):**
9. **Intake process** — raw calls, emails, documents → reviewed knowledge (Fireflies pipe, call-module capture)
10. **Validation** — catches broken links, missing metadata, leaked secrets, conflicting facts
11. **Maintenance cadence + staleness fields** *(addition)* — every fact gets a review-by date proportional to volatility (pricing: weeks; positioning: quarters; legal structure: years). Maintenance becomes a queue, not a ritual. Without this the brain becomes a polished archive of old information.

## The two discovery layers

1. **Index** — the agent finds the right source fast (retrieval)
2. **Knowledge graph** — relationships across customers, offers, processes, decisions, and work (reasoning)

## Fact record shape (canonical)

```json
{
  "id": "f-2026-08-0142",
  "domain": "sales",
  "claim": "",
  "source": { "type": "call | email | doc | public | derived", "url_or_ref": "", "timestamp": "" },
  "stated_by": "",
  "lifecycle": "unverified | current | experiment | plan | rejected | superseded",
  "sensitivity": "public | internal | confidential | restricted",
  "owner_domain_owner": "",
  "review_by": "",
  "links": ["f-...", "decision-..."],
  "written_by": "agent_or_human_id",
  "write_authority": "signet-attestation-ref | direct"
}
```

## Audit dimension: memory readiness

Score each of the eleven on the 0–3 maturity scale (**absent / ad hoc / documented / enforced**) → one memory-readiness number + the three weakest items as the prescription. Most companies score 2 on things like sensitivity labels — a policy exists, nothing checks it. **The gap between documented and enforced is exactly what we sell.**

## Where each requirement is implemented

| Requirement | Implementing component |
|---|---|
| Canonical home, domains, lifecycle | Company Brain store (append-only ledger) |
| Source links | Call Module capture + pre-call brief provenance rules |
| Sensitivity labels, write boundaries | Authority Baseline + Signet write attestations |
| Intake | Call Module (calls) + Fireflies (meetings) + doc pipeline |
| Validation, cadence | Maintain-stage jobs + Weekly Operating Review |
| Index | Atlas variable store / retrieval |
| Knowledge graph | Graph layer over fact `links` (deferred by design — Obsidian-compatible frontmatter already in place) |
