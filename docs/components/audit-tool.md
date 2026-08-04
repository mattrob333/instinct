# Audit Tool (Tier4flywheel)

> **Service:** Research · **User sees:** inside Diagnostic · **Repo:** Tier4flywheel · **Status:** built
> Written in pre-Instinct vocabulary — see the [Component Register](README.md) for current names.

**Role in system:** the audit pipeline backend — the machinery the Call Module slots into.

- Four-step pipeline: client intake → AI research → transcript paste → scored report + follow-up email
- Three audit types: AI Discovery, AI Solution Scoping, Agent Governance — each maps to a Call Module configuration
- Includes Deliverable Studio + three Claude Code skills (client onboarding, assessment reports, discovery call prep)
- Battle-tested: full code audit done, 40 passing tests
- Distribution: Tier 4 Advisors run it via SOP; advisors keep ~half of audit revenue

**Call Module relationship:** the module sits between the research step and the transcript step — it's the live-call layer the pipeline never had.
