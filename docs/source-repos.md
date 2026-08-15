# Source Repositories — Map & Harvest Plan

The historical repos Instinct is being unified from. Per [ADR-0008](adr/0008-instinct-repo-is-docs-only.md):
**this repo holds no code**; working parts are harvested into `advisor-os` (the shell) deliberately,
each harvest citing its source. Repos are archived read-only once harvested — they are the citations,
never deleted.

## Primary sources (confirmed)

| Repo | Service(s) | What it holds | Harvest |
|---|---|---|---|
| [advisor-os](https://github.com/mattrob333/advisor-os) *(private)* | The shell — becomes Instinct | Meridian-fork architecture (React/Vite/TS), seed-data store, "Cascade Mechanical" screen language | **Harvest target, not source.** Everything below lands here |
| [Tier4flywheel](https://github.com/mattrob333/Tier4flywheel) | Research; report pipeline | The working audit pipeline: intake → AI research → transcript → scored report + follow-up email; three audit types; Deliverable Studio; 3 Claude Code skills; 40 passing tests | Research agent + report generation as the Research service; the pipeline seam becomes stages 2 and 5's report step |
| [super-business-model-canvas](https://github.com/mattrob333/super-business-model-canvas) | Model, Framework | Canvas ontology, Atlas orchestrator, workflow engine (Hormozi Brain OS, Positioning Sprint), dual-output artifact+variables architecture | Canvas data model → Model service; workflow engine + Atlas → Framework service / Strategist |
| [Liveframeworks](https://github.com/mattrob333/Liveframeworks) | Framework, Strategist | **The running framework stack** — the Compiler essay's fifteen frameworks + RACI as sixteen live agents (Next.js, BYO Anthropic key): typed dependency graph (`feeds`/`SOURCES`), readiness + "wakes" scheduling, run harness producing structured artifacts with evidence refs, staleness propagation on upstream change, per-agent chat, light-paper client brief export | Three named harvests per [components/liveframeworks.md](components/liveframeworks.md): dependency graph + scheduling → Framework service; run harness + artifact/evidence/staleness model → Framework Runs over Model/Memory; the sixteen agent voices → the first Framework Run manifests. **Stays live un-archived as the public PRO-tier demo** (essay #2's clickable companion) — the one exception to rule 4, revisited once the Workspace framework surface ships ([ADR-0016](adr/0016-engagement-seeds-the-framework-stack.md)) |
| [MiniPedigree](https://github.com/mattrob333/MiniPedigree) | Organization, Capability | Org discovery flow (roster → chart → interviews → responsibilities → tasks), the **react-flow org chart UI**, Authority Baseline v0.1 schema, System Catalog v0.1 schema | Both schemas as the Organization + Capability services; the interview flow powers the Org Audit stage; the react-flow chart becomes the People-area org visual (rendered pre-call from the roster-request email, per `specs/diagnostic.md`) |
| [SignetLedger](https://github.com/mattrob333/SignetLedger) *(private)* | Governance | Attestation spec v0.2: rule packs, gate triage, hash-chained signed records, evidence packets, SOC 2 starter library; Claude Design Notary prototype | Manifest-approval flow and attestation records as the Governance service |
| [ai-skill-index](https://github.com/mattrob333/ai-skill-index) | Framework | ~60 YAML skill cards | Seed content for the framework/workflow library |

Personasmith / Soulwright (Agent service) exist as engineered prompt systems rather than a
conventional code repo — the persona-generation prompts and SPEC CARD format are the harvest;
confirm where the canonical copies live.

## Probable relatives — Matt to confirm

On-theme repos found in the account; each needs a keep / harvest / ignore call:

| Repo | Looks like | Likely relation |
|---|---|---|
| [ConstraintAudit](https://github.com/mattrob333/ConstraintAudit) | Recent (Jul 2026), constraint-named | Possibly the freshest audit-flow iteration — check before harvesting Tier4flywheel |
| [SuperAIAudit](https://github.com/mattrob333/SuperAIAudit) / [AI_Audit](https://github.com/mattrob333/AI_Audit) | Earlier audit iterations | Superseded by Tier4flywheel? Confirm and archive |
| [agentmanifest.io](https://github.com/mattrob333/agentmanifest.io) | Manifest site/spec | Directly relevant to the manifest schema (ADR-0003) — check for prior art |
| [ExpertForge](https://github.com/mattrob333/ExpertForge) | Persona factory | Possible Personasmith ancestor or home |
| [AgentOrgCompiler](https://github.com/mattrob333/AgentOrgCompiler) | Org → agents compiler | Overlaps Org Audit → Agent Build seam |
| [cabinet_metadesk](https://github.com/mattrob333/cabinet_metadesk) | The "Cabinet" substrate evaluated alongside Buzz | Runtime-adapter candidate material |
| [Tier4Graph](https://github.com/mattrob333/Tier4Graph) / [business-context-os](https://github.com/mattrob333/business-context-os) | Graph/context experiments | Prior art for the Company Model — mine for schema ideas, likely archive |
| [OrgMax](https://github.com/mattrob333/OrgMax) / [orgmax2](https://github.com/mattrob333/orgmax2) / [Org-Chart](https://github.com/mattrob333/Org-Chart) / OrgChat* | Org-chart lineage | Pedigree ancestors — archive |
| Pedigree* (Pedigree, Pedigree3, pedigree4, PedigreeDocs, microsites, gtm, training-data) | The Pedigree constellation | MiniPedigree is the live one; mark the rest archived |

The Buzz fork was not found under this account — locate or note where it lives before the
Collaboration harvest.

## Pattern sources (ideas, not code)

Projects reviewed for mechanics worth adopting; nothing merges from them, and they stay their own
products.

| Source | What it is | What was taken |
|---|---|---|
| **Waveforge** (Matt's meta-builder; specs + `product-forge` skill, no repo in this account — lives in Matt's files) | A governed spec factory: idea → staffed personas → critique waves → ruled objections → hash-bound approvals → PR | Five patterns, adopted in [ADR-0009](adr/0009-adopt-waveforge-patterns.md): approval staleness invalidation (→ Governance, [signet.md](components/signet.md)); the four-layer build-spec method for Phase 2+; the plain-language surface rule; the listener contract (one question per turn, never answer for the human); never invent a number. Its wave machinery and critic roster were deliberately **not** adopted. |

If Waveforge becomes a build dependency rather than a pattern source, bring its repo into this
table properly with a URL and harvest plan.

## Harvest rules

1. **Nothing moves in bulk.** A harvest is a named piece (a schema, a flow, an engine) landing in
   `advisor-os` with a commit message citing `source: <repo>@<ref>`.
2. **The register row updates on harvest** — status moves, and the component page notes the new
   location.
3. **Reworked ≠ re-sourced.** Once harvested, the source repo is frozen history; changes happen
   in the shell and are documented here, not upstream.
4. **Archive after harvest.** GitHub-archive each source repo once its useful parts have landed,
   so nobody (human or agent) builds on a dead branch of history.
