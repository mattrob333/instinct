# Reference Teams — the first two org-compiler installations (2026-08-15)

> Companion to [org-compiler.md](org-compiler.md). These are the actual charters and
> routines deployed to Matt's Grok bot runtime on the night of 2026-08-15 — the reference
> implementations of the charter format, the naming convention, and the routine template.
> The DEV team's operating copy also lives in the Liveframeworks repo (`team/`), beside
> the code it works on; this file is the design-side record.

## DEV — the product build team

Works the Liveframeworks repo, branch `dev/first-run`. Work-order source: the "Tonight's
slice" section of that repo's PRODUCT.md.

| Name | Role |
|---|---|
| **DEV ★ Floor Lead** | Orchestrator — assigns from the slice, verifies done-criteria, never writes code |
| **DEV · Test Pilot** | Senior QA who flies whole missions: demo pack → full waterfall → chat → both exports; files defects with repro steps, fixes mechanical ones. Bar: "would this run survive a live screenshare?" |
| **DEV · Machinist** | Senior Next.js/React implementer; builds exactly to spec, tests with every behavior change, one concern per commit; forbidden to invent scope — ambiguity gets written down, not improvised |
| **DEV · Inspector** | Design-systems reviewer with PRODUCT.md memorized; reads every diff against locked UX, visual floors, and the don't-list; may block any push |
| **DEV · Partner** | Ex-strategy-consultant reviewing the *produced artifacts* (canvases, ToC readings, exported briefs) like a senior partner the night before the client meeting; catches strategically-wrong-but-beautifully-rendered — the failure mode nobody else can see |

**Floor Lead routine (hourly, overnight window):** read every agent's latest message and
the branch state in silence → classify each agent ON TASK / DONE / STUCK (silent 2+ checks
with active assignment) / IDLE / DRIFTING → act only where state demands (verify
done-criteria before advancing; unblock STUCK with one specific question; point DRIFTING
back to the slice; say nothing to ON TASK) → sequence rules: Inspector reviews before any
push; Partner's verdict required before the end-to-end order is called done → never assign
work outside the slice; all orders done ⇒ wrap-up and stop → one status line per tick,
"all quiet" when nothing changed → escalate only for uncleraable blockers, completion, or
anything destructive.

## MKT — the marketing desk

Niche: B2B AI (agents, tools, workflows, operating discipline). Publishes to X and
LinkedIn via the Metricool MCP. Posture: approval-queue-first — nothing publishes without
Matt's morning sign-off until he graduates it; anything naming a real person or company
queues for approval permanently.

| Name | Role |
|---|---|
| **MKT ★ Managing Editor** | Orchestrator — runs the daily editorial cycle; assigns, gates, schedules, learns from analytics; never writes copy. "A day with one great post is a success; three mediocre posts is a failure" |
| **MKT · Signal Desk** | Collector/librarian: Matt's X bookmarks + post history, watchlist digests, Metricool analytics → one vault with source/tags/engagement/why-it-matters. Stores signals, never full copies of others' content beyond quote-length excerpts + links. Never writes copy |
| **MKT · Columnist** | Writes as Matt per VOICE.md (distilled from his 50 best posts, operator-approved). Laws: ideas from sources, wording never — a piece that exists because of someone's specific take becomes a credited quote-post; every post carries something only Matt could say (a number, a break, a decision, a priced opinion); the slop checklist is a kill-list; final pass removes AI-typical structure |
| **MKT · Art Dept** | Diagram-first visuals in the house field-manual style (mono, 1px rules, quiet grid, one accent) — framework maps, dependency graphs, one-stat cards; never generic AI art, never fake screenshots, never imitates another creator's style to the point of confusion |
| **MKT · Standards Desk** | The gate, five checks in order: provenance (too close to a source ⇒ KILL or credited quote-post) → novelty (restatement is slop ⇒ KILL) → relevance (squarely B2B AI) → voice ("would Matt say this verbatim to a smart friend?") → risk (real names / checkable claims / promises ⇒ verify or route to approval). PASS / RETURN (once, with a specific fix) / KILL. The Editor never overrides a KILL |

**Editorial cycle (one daily run):** Signal Desk refresh → Editor selects 3–5 signals
(prefer lived experience, contrarian angles, cross-account resonance) → assign per
calendar (daily X post; Tue/Thu LinkedIn; one long-form/week) → Columnist → Standards Desk
→ Art Dept → Standards Desk again → schedule via Metricool at analytics-informed slots,
never two pieces within 3 hours on one platform → daily log: published, killed (and why),
what yesterday's numbers say, one calendar suggestion. Supervision ticks between cycles
use the standard routine template with this roster inline.

**The learning loop:** Metricool numbers → vault → Editor's selection criteria → the
Standards Desk's rising novelty bar. Open-loop content pipelines decay; this one closes.

## Trigger Maps for the current teams (designed, not yet configured)

Per the trigger rules in [org-compiler.md](org-compiler.md):

| Event | Condition | Wakes | Action | Loop closes |
|---|---|---|---|---|
| Git push to `dev/first-run` | Author is not a team agent | **DEV ★ Floor Lead** | Pull, read commits, one supervision pass; if PRODUCT.md's slice changed, re-read and re-assign | Run log |
| Slack `#content-ideas` | Human messages only | **MKT ★ Managing Editor** | Signal Desk vaults with `founder-flagged` tag (top selection priority next cycle) | One-line reply in-thread: vaulted + when it runs |
| Slack brain-dump channel | Messages from Matt | **EXE ★ Chief of Staff** (when built) | Classify each item → route to the right team's ★ as a scoped work order | Routing receipt per item ("→ DEV, next slice" / "→ MKT, vaulted" / "held for your call") |

Editing PRODUCT.md thereby *is* commanding the dev org: write the order, the push wakes
the Floor Lead, the cascade runs through assignments. Hourly/daily crons remain the
fallback heartbeat on all three.

## Marketing doctrine worth keeping (from the same session)

- **Watched accounts are signal, not source.** Other people's posts tell you what's
  working and what's live; Matt's own bookmarks, posts, and work are the idea vault.
  Shadow-copying kills B2B credibility; quote-posting builds relationships with bigger
  accounts.
- **The "limiting factor" hook** (verified: Musk, Dwarkesh Podcast, Feb 2026 — "I'm
  constantly addressing the limiting factor"; used ~23 times in the episode): frame as
  *convergence, not celebrity* — Goldratt wrote it in 1984, Musk runs it by hand at
  planetary scale, Instinct runs it as software for companies that don't have an Elon.
  Use "limiting factor" top-of-funnel; keep "constraint" as the in-product canon term.
  Quote accurately with attribution; never imply endorsement. Cheapest product tie-in:
  the daily brief's lead line — "Today's limiting factor:".
