# Tier 4 System — The Forward-Deployed Strategy System

> **One line:** We don't bring AI to your business — we bring your business to AI.
>
> **The motion:** Sell a diagnostic. The diagnostic populates a living company brain. The brain makes agent harnesses — fine-tuned to the business, owned by named humans, fully auditable — the obvious next purchase.

## Why this exists

This system is spread across six repos and five product concepts that grew independently. Individually they look like tools. Together they are one thing: a **forward-deployed strategy system** in the Palantir / 8090 mold — where the durable business is not the intelligence, but the *harness around it*: ontology, lineage, governance, auditability.

- **Palantir's** product is the ontology; forward-deployed engineers are the delivery mechanism that populates it.
- **8090's** pitch: AI can already write code; the hard part is governance, audit trails, and keeping systems coherent as dozens of agents modify them.
- **Ours:** the ontology is the consulting framework library (BMC, value chain, org/responsibility map) rendered as a living database. The **Call Module** is our forward-deployed bootcamp — it populates the ontology *while the client watches*.

## The stack in one paragraph

The **[Call Module](docs/02-call-module-spec.md)** (a guided, visual audit call) seeds a client's **[Company Brain](docs/05-second-brain-standard.md)** with a best-in-class-vs-actual delta across the Business Model Canvas — surfacing the constraint to attack. The full mapping suite deepens the brain: **[Pedigree](docs/components/pedigree.md)** maps people → responsibilities → tasks → scopes; **[Super BMC / Atlas](docs/components/super-bmc-atlas.md)** runs framework workflows against the brain; the **System Catalog** maps the tech stack, MCP servers, and API scopes to human owners. From the gap analysis, agents are prescribed and built — governed by **[Signet](docs/components/signet.md)** attestations so every agent action traces to a human authority and a rule. Live feeds (Fireflies meeting transcripts, business data) keep the brain current instead of letting it decay into a polished archive.

## Reading order

1. [The Thesis — Business Legibility & Throughput](docs/00-thesis.md)
2. [System Map — how every piece connects](docs/01-system-map.md)
3. [Call Module v1 Spec — the wedge product](docs/02-call-module-spec.md)
4. [Business Model — diagnostic → mapping → harness retainer](docs/04-business-model.md)
5. [Company Brain Standard — the memory operating system](docs/05-second-brain-standard.md)
6. Component pages: [Advisor OS](docs/components/advisor-os.md) · [Audit Tool](docs/components/audit-tool.md) · [Super BMC/Atlas](docs/components/super-bmc-atlas.md) · [Pedigree](docs/components/pedigree.md) · [Signet](docs/components/signet.md) · [Personasmith](docs/components/personasmith.md) · [Buzz Roundtable](docs/components/buzz-roundtable.md)

## Repos

| Repo | Role |
|---|---|
| Tier4flywheel | Audit pipeline (intake → research → transcript → scored report) |
| Super BMC app | Canvas + Atlas agent + framework workflow engine |
| MiniPedigree | Org/responsibility mapping, Authority Baseline + System Catalog schemas |
| Signet Notary prototype | Attested approval surface (Claude Design bundle) |
| Meridian fork | Advisor OS frontend architecture (React/Vite/TS, seed-data store) |
| ai-skill-index | YAML skill-card catalog → future workflow library seeds |
