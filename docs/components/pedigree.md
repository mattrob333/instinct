# Pedigree (MiniPedigree)

> **Service:** Organization · **User sees:** People · **Repo:** MiniPedigree · **Status:** schemas spec'd
> The **System Catalog** described below is a separate service (Capability → Systems) that
> happens to live in this repo — see [system-catalog.md](system-catalog.md) and the
> [Component Register](README.md).

**Role in system:** human-side authority discovery — who exists, what they're responsible for, what tasks that implies, what scopes those tasks need.

- **The proprietary onboarding flow:** upload roster + manager relations → auto org chart → interview down the hierarchy → responsibilities → tasks → agents buildable from tasks, with each person's scopes/guardrails bounding what agents can exist
- **Authority Baseline v0.1** (seam artifact): principals, responsibilities→tasks→scopes, approval rights, per-assertion provenance, IdP reconciliation, quarterly recert lifecycle. Emitted by the responsibility audit; ingested by Signet and Atlas
- **System Catalog v0.1:** maps the software stack; catalogs scopes from IdP app index, MCP manifests, OpenAPI docs, interviews. Enables agent manifest composition via the **task × holdings × capabilities** join; data-class tags; drift detection via catalog diffs
- **Market position:** post-Entra-Agent-ID GA, positioned on cross-system effective-access reconciliation + on-demand audit-evidence packets; strategic direction = build to be acquired by an identity/security player
- Pipeline: Wesco (Ryan Lougheed) design-partner track — two demos requested (agent issuance flow; scope-block log)

**Consumes:** roster, IdP data, interviews. **Produces:** Authority Baseline, System Catalog, org records in the brain.
