# The Operator's Manual — the humans' half of a team install

> **Status:** brainstorm, pre-ADR ([ideas/README](README.md)); companion to
> [org-compiler.md](org-compiler.md). This is the **fifth export artifact**: every team
> install ships charters, an orchestrator charter, routines, a Trigger Map — and this
> manual, filled in for that company, telling its humans how to run what was installed.
> "Train the humans to keep them running" is half the service; this document is that half.

## The system on one page (the mental model every human needs)

- **Charters** say *who* — each agent's identity, mandate, inputs, outputs, done-criteria,
  guardrails. Charters are documents in the repo, not chat history.
- **Work orders** say *what* — a durable, priority-ordered list in a known document (never
  in chat). Agents build nothing that isn't on it.
- **Routines** are the heartbeat — scheduled supervision ticks where each team's ★
  orchestrator checks its roster and advances work.
- **Triggers** are the nerves — events from where humans work (Slack, git, issues,
  alerts) that wake a ★, which classifies and assigns. Cascades happen by assignment.
- **Approval queues** are the safety — outward-facing work waits for a human until the
  owner graduates it; some categories (real names, money, promises) never graduate.
- **The naming convention is the org chart** — `TEAM ★/· Role`; ★ marks the one
  orchestrator per team; only ★ agents receive cross-team traffic.

**The prime rule for every human in this manual: manage the charter, not the agent.**
Corrections typed into chat evaporate on the next run; corrections written into a charter
or work-order document persist forever. If an agent did the wrong thing, the fix is
almost always a sentence added to a document — not a scolding in a thread.

## The three human roles

### 1 · The Owner (the executive — one per install)

Owns the whole apparatus and the only authority that can change its structure.

**Daily — the Morning Read (10–15 min):**
1. Read each ★'s run log since yesterday (or EXE's digest once it exists).
2. Clear the approval queue: approve, edit-then-approve, or kill. Your edits are
   training data — the desk learns your taste from what you change.
3. Read any escalations; answer with decisions, not effort.
4. Write or adjust the work-order slice for the day/night ahead. This is the highest-
   leverage quarter hour: the slice is how you command the org.

**Weekly (30 min):** skim one team's raw output end-to-end (not the logs — the actual
work); check charter staleness (did the org, tools, or constraint change? re-issue
affected charters); review what the judges killed and why — the KILL log is where
quality lives; decide any graduation (approval queue → auto) or revocation.

**Never:** reply to worker agents directly (route through the ★), hand-edit an agent's
output artifact (fix the charter and re-run), or let a team run more than a week without
reading its actual output.

### 2 · Section Stewards (a named human per team or group of teams)

The org audit assigns each agent team a human steward — ideally the person whose real
department the team serves (the wholesale lead stewards the wholesale desk). Stewardship
is a 10-minute daily ritual, not a job.

**The daily check-in:**
1. **Read the ★'s log lines** since your last check. "All quiet" ticks are good news.
2. **Scan for the four red flags** (below). Anything red: pause the routine (the Active
   toggle), note what you saw, tell the Owner.
3. **Spot-check one output** — one post, one commit, one quote, one report. Judge it as
   the professional you are: would you sign it?
4. **Answer the team's escalations** that are yours to answer (facts about your
   department, priorities within your section). Decisions above your section go to the
   Owner.
5. **Feed the team** — the section runs on your department's reality. New account, new
   rule, staff change: tell the ★ (or better, get it into the intake documents).

**The four red flags:**
- **Invented work** — the ★ assigning tasks that aren't on any work order. (The classic
  3 AM failure.) Pause and report.
- **Silent agent** — a worker holding an active assignment with nothing to show across
  multiple ticks, and a ★ not flagging it.
- **Drift** — output sliding off-charter (the Columnist reviewing gadgets, the wholesale
  desk quoting retail). Point the ★ at the charter; if it recurs, the charter needs a
  sentence, not the agent a reminder.
- **Storm** — sudden bursts of messages, duplicate work, or agents reacting to each
  other. Almost always a trigger wired against the safety rules (worker-level trigger,
  or an agent waking on its own channel). Pause the routine first, debug second.

**Green flags** (what healthy looks like): quiet logs with occasional specific actions;
KILLs with good reasons; escalations that are real decisions; output you'd sign.

### 3 · The Notary (where issuance is governed — per [ADR-0011](../adr/0011-notary-authority-is-client-side.md))

When installs run under full governance, the client-side notary signs new agent issuance
and scope changes. In light installs the Owner wears this hat; the manual's rule either
way: **no new agent, no widened scope, no new outward channel without a named human
signing it.** Stewards request; they never sign their own section's expansions.

## Onboarding a new steward (first week)

Day 1: read this manual + your section's charters and Trigger Map (30 min).
Day 2: shadow the Owner's morning read.
Days 3–5: run your daily check-in with the Owner reading over your shoulder async.
Week 2: solo, with the Owner reviewing your section weekly. That's the whole ramp — the
product carries the expertise; the steward brings judgment about their own department.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Agent silent for days | Assignment ambiguous, or agent lost its charter context | ★ re-issues the assignment with the charter quoted; if recurring, sharpen the charter's done-criteria |
| ★ inventing tasks | Work orders ran dry mid-window | Add "finished team at rest is success" to its routine (it's in the template — check it survived install); refill the slice |
| Message storm | Trigger on a worker, or agent waking on its own channel | Pause routine; move trigger to the ★; exclude agent-authored messages; split work/log channels |
| Duplicate work | Same event triggering twice, or two ★s claiming one item | Add idempotency line to the ★ routine ("same event twice = no new work"); route the item type to exactly one team in EXE's routing table |
| Quality sliding | Judge and producer merging (one agent "saving time"), or VOICE/charter staleness | Re-separate the roles; refresh the source document; check the KILL log went quiet (a quiet judge is a broken judge) |
| Output wrong but confident | Charter lacks a grounding rule | Add the provenance line: every claim cites a source, an upstream artifact, or is labeled inference |
| Steward overwhelmed | Section too big or triggers too hot | Split the section; cool trigger conditions; remember stewardship is 10 minutes — if it isn't, the org design is wrong, not the human |

## What this manual is NOT

Not a prompt-engineering guide (charters are maintained through the install's change
process, signed where governance applies), not a replacement for the Weekly Operating
Review (the manual keeps teams healthy day to day; the review keeps the *model* true),
and not optional — an install delivered without a filled manual and named stewards is
half an install.

## Export checklist addition

The filled manual for a client install must contain: the roster of humans (Owner,
steward per section, notary) drawn from the org audit; each steward's section, check-in
ritual, and escalation boundaries; the install's specific approval-queue rules and
graduation criteria; and the troubleshooting table extended with any install-specific
failure modes discovered during the first week of operation.
