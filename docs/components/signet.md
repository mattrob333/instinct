# Signet (alt: Notary)

> **Service:** Governance · **User sees:** Governance · **Repo:** Signet Notary prototype · **Status:** spec v0.2 + prototype
> Written in pre-Instinct vocabulary — see the [Component Register](README.md) for current names.

**Role in system:** the attested human-in-the-loop primitive — the trust layer that makes governed agents sellable.

- **Concept:** a rule-aware agent walks a human through a compliance/approval workflow; each approval logs a signed attestation against the governing rule; the audit trail is a *byproduct* of doing the work
- **Spec v0.2:** rule packs, three-outcome gate triage, signed hash-chained attestation records, authority model, evidence packet export; SOC 2 starter library (access provisioning, change management, quarterly recert, privileged/break-glass) written from the auditor-evidence lens
- **Notary model:** any person with approval authority over another; notaries authenticate, get channel access + approval grants; stylized signing control so signing feels like signing
- **Demo flow:** requester asks for an agent → channel agent proposes a manifest (instructions/tools/scopes) → notary trims via checkboxes → signs → manifest issued to requester's DMs
- **Surface:** A2UI catalog-whitelisted components tied to authenticated login; Buzz/Cabinet evaluated as substrate; Claude Design Notary prototype exists
- **Ambition:** public recognition for the idea + a sellable proprietary asset (~8 figures target)

**Consumes:** Authority Baseline, rule packs, System Catalog scopes. **Produces:** attestation records, evidence packets, write-authority for brain mutations.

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
