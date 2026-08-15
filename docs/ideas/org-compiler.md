# The Org Compiler — the diagnostic's output is a staffed org, and installing it is the service

> **Status:** brainstorm, pre-ADR ([ideas/README](README.md)) — but unlike the other ideas,
> **this one has been executed once** (2026-08-15, see [reference-teams.md](reference-teams.md)),
> which makes it the strongest ADR candidate on the shelf.
> **One line:** LiveFrameworks + Instinct build a company's context; the export is a set of
> agent-team charters matched to that company; installing those teams on the client's
> runtime — and training the humans to run them — is the service.

## What was proven on 2026-08-15

The full loop ran by hand, on our own business, in one night:

1. **Context** — PRODUCT.md, ADR-0016, demo packs (the Company Model for this business)
2. **Constraint** — "the flow must produce a clean Driftline run" (the Gap service's call)
3. **Roles chartered** — a 5-agent dev team and a 5-agent marketing desk, each role a
   written charter (mandate, reads, outputs, done-criteria, guardrails)
4. **Deployed to a runtime the operator already uses** — the Grok bot app, with its
   agents-and-sections model. Per [ADR-0003](../adr/0003-runtime-agnostic-agent-manifests.md)
   this is a runtime adapter target — **the first one actually used**, ahead of Copilot/Slack
5. **Human accountability retained** — supervision routines log to the operator; approval
   queues gate anything outward-facing; the morning read is the Weekly Operating Review at
   daily cadence

The decisive discovery: **the compiler's output format is prose with authority attached.**
A charter document commanded an overnight dev team; five paragraphs staffed a marketing
desk. No exotic infrastructure — manifests as markdown, deployed by paste.

## The charter — the Agent service's standard output format

Every role, six fields:

1. **Expert identity** — who this agent is (the persona line)
2. **Mandate** — what it exists to produce
3. **Reads** — its inputs, named explicitly
4. **Produces** — its outputs, named explicitly
5. **Definition of done** — objective, checkable
6. **Guardrails** — what it must never do; where it must stop and escalate

Plus two structural laws that made the teams work:

- **The orchestrator assigns but never produces.** One per team.
- **Judges never share a brain with producers.** Review roles (Inspector/Partner,
  Standards Desk) are separate agents whose block/KILL the orchestrator cannot override.

The sixteen Liveframeworks framework agents already satisfy this format — `FW[id]`'s
`role`/`voice`/`reads`/`docs`/`insight` plus `artifactIsComplete` map onto the six fields,
and they carry what human-team charters lack: a typed dependency graph. A small generator
reading `frameworks.js` can emit their charters mechanically (planned:
`scripts/export-charters` in the Liveframeworks repo) — that script is the first real
runtime adapter, ADR-0003 made executable.

## The naming convention — the org chart serialized into the agent list

Deployment runtimes give a flat agent list, so the name carries the structure:

**`TEAM ★/· Role`** — e.g. `DEV ★ Floor Lead`, `DEV · Test Pilot`, `MKT · Standards Desk`.

- Team prefix (3–4 caps) first — typing the prefix filters the team
- `★` marks the one orchestrator per team; only ★ agents receive cross-team traffic
- Role names are handles, not job descriptions — the charter holds the detail
- Reserved prefixes so far: `DEV` (product build), `MKT` (marketing desk), `FW` (the
  framework agents, `FW ★ Strategist` orchestrating), `EXE` (the operator's front door),
  `ZZ` (retired agents that can't be deleted — sink them)
- This is "sell a role, not an agent" ([ADR-0012](../adr/0012-managed-role-delivery-model.md))
  serialized into a string; the export emits names in this format so any client's stack
  reads as an org chart at a glance

## The routine — supervision loops for stateless orchestrators

Scheduled routines fire stateless, so **the roster must live inside the routine
instruction** — names, one-line mandates, and authority relationships (who blocks whom),
plus a pointer to a durable work-order source (a repo doc, never chat history). Template
mechanics, proven on the first run:

- Hourly, not sub-hourly — each tick is a management window, not a heartbeat
- Each tick: read state silently → classify every agent ON TASK / DONE / STUCK / IDLE /
  DRIFTING → act only where state demands → one status line → end
- **A tick where nothing changed produces nothing** — "all quiet, no action" is a valid,
  good result
- **Never invent work.** Assignments come only from the standing work orders; a finished
  team at rest is success. (The classic 3 AM failure mode of cron orchestrators is
  manufacturing tasks to justify the tick.)
- Escalate to the human only for: uncleraable blocker, all orders done, or anything
  destructive about to happen

Full filled examples: [reference-teams.md](reference-teams.md).

## EXE ★ Chief of Staff — the operator's front door (new surface)

Not on the org chart yet, and it needs to be: one agent the operator brain-dumps into —
diary, ideas, requests, mixed together — which classifies each item and routes it to the
right team's ★ orchestrator as a scoped work order. It is the Pulse for a *person*:
intake → classify → route → governed work. Only ★ agents and the operator talk to it.
This is what makes a nine-agent apparatus feel like one employee.

## Triggers — wiring the org to where humans work (the Pulse, on today's runtimes)

Deployment runtimes support event triggers alongside schedules (observed in Grok bot:
Slack message, Teams message, Git event, Linear issue, Sentry alert, PagerDuty incident).
An event trigger is a nerve: humans doing work — posting in a channel, pushing code,
filing an issue, tripping an alert — wakes the right agent team. This is the Pulse's
intake → classify → route loop running on a commodity runtime, today.

Rules, learned before the failure modes teach them:

1. **Triggers fire orchestrators (★ or EXE), never worker agents.** One event → one ★
   run → explicit assignments. Multiple workers triggered on the same event is
   uncoordinated reaction, not an org.
2. **Cascade by assignment, not by chained triggers.** Downstream agents run because the
   ★ assigns them; never wire trigger→trigger. Assignment cascades are debuggable and
   stoppable; trigger chains are storms.
3. **Loop safety:** an agent that writes to a channel must never be woken by that
   channel. Exclude agent-authored messages from conditions, or split surfaces — humans
   write in the work channel, agents report in a `-log` channel.
4. **Filter at the trigger, judge at the orchestrator.** Narrow conditions (channel,
   keyword, label, path); then the ★'s first step is the Pulse question — act, or just
   note? Most events update state and end silently. Idempotency: the same event seen
   twice produces no duplicate work.
5. **Schedule stays as the fallback heartbeat.** Events are the fast path; the periodic
   tick catches what events missed. Both read the same work-order source.
6. **Close the loop where the human works.** Human-triggered runs post their outcome
   (done / queued / "need X from you") back into the originating thread.

The export therefore includes a **Trigger Map** per team: event source → condition →
which ★ wakes → what it does → what cascades → where the loop closes. The org audit
supplies the human rituals and the System Catalog supplies the event sources; a team
whose humans live in Slack gets Slack nerves, a team whose work is a repo gets Git
nerves.

## The team export — what a client installation ships

Five artifacts per team, no exceptions:

1. **The role charters** (six fields each, one file per role or one team file)
2. **The orchestrator's charter** (same format + the two structural laws)
3. **The pre-filled routine** (roster inline, work-order source named, cadence set)
4. **The Trigger Map** (event nerves per the rules above; schedule as fallback heartbeat)
5. **The Operator's Manual, filled in** — the humans' half: Owner ritual, a named
   Section Steward per team with their 10-minute daily check-in, red flags,
   troubleshooting, and the no-signature-no-new-agent rule
   ([operators-manual.md](operators-manual.md)). An install without named stewards and a
   filled manual is half an install.

Plus the naming convention applied, and an approval-queue-first posture for anything
outward-facing until the client's owner graduates it.

## The service (the business framing — why this is a cartridge, maybe THE cartridge)

"Creating the full org structure and building it in the client's runtime" is a sellable
engagement in its own right — the natural Stage 6–7 productization:

- The diagnostic maps the company and names the constraint (existing motion)
- The prescription includes **teams, not just agents**: which departments get an agent
  desk, chartered from the captured Company Model — the org audit supplies the humans
  each team reports to; the System Catalog supplies the tools each charter may touch;
  Signet governs issuance
- Installation = deploy charters + routines to the client's runtime (Grok bot today;
  Copilot/Slack per ADR-0003 tomorrow), then **train the humans to run them** — the
  morning-read ritual, the approval queue, the roster hygiene
- The retainer keeps the charters true as the model changes (a charter is downstream of
  the org audit; when the org changes, charters go stale — Memory's staleness discipline
  applies to teams too)

Catalog entry added to [campaign-cartridges.md](campaign-cartridges.md) ("Team Install").
Eating our own dog food is the proof asset: this business is run by teams produced this
way, and the run logs are the demo.

## Open questions for the graduating ADR

1. Charter format: freeze the six fields as the Personasmith/Agent-service output schema?
   How do charters relate to full Agent Manifests (charter = the human-readable projection
   of a manifest, or the manifest itself for chat runtimes)?
2. Where does the Chief of Staff live in the register — a new service, or a personal
   projection of the Pulse?
3. Grok bot adapter: what's actually exportable programmatically vs. paste-installed?
4. Staleness: what upstream changes (org audit, System Catalog, constraint) force a
   charter re-issue, and does that go through the notary again?
