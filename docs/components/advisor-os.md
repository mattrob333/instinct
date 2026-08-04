# Advisor OS (working name: CompanyOS)

> ⚠️ **This is not a component — it is Instinct itself.** The app shell that hosts every service.
> Filing it beside Signet and Pedigree is what made the system look like eleven tools instead of
> one product. Kept for its architecture and ownership detail; read it as "how Instinct is built."
> · **Repo:** Meridian fork · **Status:** in progress · See the [Component Register](README.md).

**Role in system:** the unified app shell — the one codebase hosting the Call Module, the Company Brain, the framework library, and the advisor workflow from intake to proposal.

- **Architecture:** Meridian fork (React/Vite/TS) + seed-data store, skinned with the "Cascade Mechanical" 15-screen design language. Seed-driven so the app doubles as the clickable demo; backend replaces the seed store later.
- **Backend:** Postgres + append-only event ledger; Super BMC backend as initial foundation. Jesse owns backend; Matt owns frontend.
- **Flow it implements:** advisor inputs company → pre-call research → Call Module session → transcript parse → constraint identified → agent/workflow library matched → prescription/proposal.
- **Design decision:** Pedigree-style org discovery questions are blended into BMC intake so one discovery call populates both the canvas and the Org tab.
- **Frameworks Library:** typed framework-contract modules rendered by Method Catalog / Detail / Workspace screens.

**Consumes:** precall_brief.json, BIC templates, framework contracts. **Produces:** Company Brain records, scored reports, proposals.
