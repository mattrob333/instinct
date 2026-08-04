# Buzz Roundtable (channel orchestrator)

> **Service:** Collaboration · **User sees:** Workrooms · **Repo:** Buzz fork · **Status:** prototype
> Written in pre-Instinct vocabulary — see the [Component Register](README.md) for current names.

**Role in system:** the collaboration surface where humans and governed agents actually work together — the "Operate" stage UI.

- Fork of Block's Buzz; 156 agency-agents from the expert-roundtable skill converted to callable persona packs
- **Per-channel silent orchestrator:** staffs expert teams, routes by expertise (no @mention friction), runs phased turn-taking, tracks open items, synthesizes on demand
- **Two-tier design:** workspace-level orchestrator provisions/staffs channels from intent ("work on our outreach" → marketing/sales/CS channels); per-channel agents chime in by expertise with the human steering
- Experts know their limits and request other experts; orchestrator recruits from catalog or commissions via Personasmith
- Human controls: steer, stop-and-synthesize into formal docs, save to channel files → these become brain intake
- Strategy: use it, open-source it for recognition, leverage commercially for Tier 4

**Consumes:** persona packs, channel context, brain facts. **Produces:** decisions, artifacts, and captured context flowing back into the brain.
