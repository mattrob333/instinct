# Spec — The Diagnostic Session

> **Provenance:** originally the "Call Module v1 Spec". Kept in its original engineering detail —
> the mechanics are current; only the names moved (Call Module → Diagnostic Session, Company
> Brain → Company Model/Memory; see [CONTEXT.md](../../CONTEXT.md)). Flow context:
> [02-system-flow](../02-system-flow.md), stages 2–3 and 5.
>
> **Additions since original (binding):**
> - **Value-chain capture** is part of the session: questions engineered so the transcript yields
>   a detailed map of how value flows through the company ([02-system-flow](../02-system-flow.md), stage 3)
>   — and it gets its **own on-screen graphic**, same treatment as the canvas: clickable steps,
>   numbers accumulating per step as the client talks, the bottleneck highlighted.
> - **The org audit is mandatory**, not an optional module ([ADR-0002](../adr/0002-org-audit-mandatory.md));
>   the session or a scheduled second call must budget for leadership-level org capture.
> - **Org chart renders before the call, not during it:** a roster-request email (names + who
>   reports to whom) goes out at intake; the interactive chart (react-flow lineage from
>   MiniPedigree) is on screen when the session starts. Call time is spent on what the chart
>   can't know — responsibilities, tasks, gaps — and each flagged gap can book a follow-up
>   meeting with the right person.
> - **The canvas is the real canvas:** the on-screen BMC uses the true Osterwalder layout,
>   clickable, one section lit at a time, scored sections carrying their delta.
> - **BIC is calibrated, never aspirational-only:** the benchmark lane leads with the client's
>   **next rung** — sized to their band (templates carry size-banded profiles) — with the
>   top-decile **north star** shown beside it. Never prescribe Amazon to a two-person shop; the
>   ask is always the reachable step.
> - **Capture is layered, natural-language-first:** (1) live transcription is the ambient primary
>   capture — an AI listener drafts fact cards from the audio and keeps a next-question hint
>   current, so nobody types on the call; (2) the advisor's hands do only judgment — ✓ promote,
>   ✕ reject, 0–3 score, constraint flag; (3) the post-call transcript parse (already below) is
>   the backstop so nothing said is lost and a mid-call transcription failure degrades
>   gracefully. Engineering choices (API, latency, consent, cost) are a Phase-1 map ticket.
>   The listener obeys the **listener contract** ([ADR-0009](../adr/0009-adopt-waveforge-patterns.md),
>   item 4): one question per turn, and it never answers on the client's behalf — a drafted fact
>   is a *proposal*, never auto-promoted; a guessed answer that looks correct is the failure mode.
> - **Every surface has three temporal states — Prepared, Live, Reconcile:** *Prepared* (pre-call):
>   the workspace opens on the Diagnostic, canvas pre-shaded with unverified counts, 2–3 generated
>   questions per section, org chart rendered from the roster email; Home is a skeleton
>   ("diagnostic scheduled, N facts awaiting verification") — Home earns its content only after a
>   constraint is agreed. *Live* (in-call): **Present mode** is what the client sees on the screen
>   share — the section's BIC statement plus its 2–3 questions in large type, nothing else; the
>   transcript never scrolls on screen; drafted facts accumulate in a quiet counter. **Work mode**
>   (the three-lane view) is the advisor's ten-second section-close view: confirm/kill drafts,
>   score 0–3 with the client watching, flag, next section. *Reconcile* (post-call): full-transcript
>   parse proposes enrichments, advisor resolves and publishes, report generates, Home lights up.
> - **Parsing is three passes, not one button:** pass 1 continuous (audio → draft cards), pass 2
>   at each section close (sweep of that section's transcript), pass 3 post-call (full transcript
>   → enrichments → advisor approval → publish). If live transcription fails, the session still
>   works — pass 3 carries the whole load.
> - **The session is ONE surface with FOUR sub-tabs — Canvas, Value Chain, Org, Systems**
>   (Matt, 2026-08; Systems added after demo review):
>   these are the three frameworks a live 1:1 call walks to capture tribal knowledge public
>   research can't reach. They share one interaction grammar per unit (a canvas section, a chain
>   step, a person): **2–3 talking points → ambient capture → Extract → save & next.** The
>   capture panel shows the conversation accumulating for that unit; *Extract* turns it into
>   structured facts (available live, or later as "Extract from transcript" in Reconcile). All
>   nine canvas sections are workable, each with section-specific talking points — Segments talks
>   ICP/avatar, Costs and Partners may carry their own layouts. This supersedes the earlier
>   three-lane-per-section ceremony where it conflicts: fewer moving parts on screen, same
>   provenance underneath.
> - **Every section leads with BIC prompt cards** (Matt, 2026-08): 2–3 compact cards per unit —
>   "what the best in their class do," inferred by the Research pass and calibrated to the
>   client's size band — shown above the questions. They educate, spark the "we don't have that"
>   response, and give a shy client something concrete to react to; a client's reaction to a card
>   is itself signal (surfaced in the transcript, feeds Run Audit). The Systems tab additionally
>   carries a **category memory-jogger** rail (commerce/CRM, accounting, comms, files, marketing,
>   ops, AI tools, logins & keys) for clients who go quiet when put on the spot.
> - **Systems is captured during the diagnostic, not after:** the stack conversation (the tool
>   walk order-to-cash, single-person logins, what's still on paper) is a session sub-tab. What
>   it captures catalogs into the Systems page; API and MCP-server documentation drafts
>   automatically in Reconcile; and stack findings (an unowned edit-for-all price sheet, a paper
>   log behind a customer promise) are constraint signals that feed Run Audit.
> - **The capture surface is a chat composer:** a full-width input docked at the bottom of the
>   session — live transcript flowing as the "typed" text, a Record toggle, type-or-talk, and
>   Extract where a send button would be. Content above it keeps center stage.
> - **The Company Model page is the payoff and the first deliverable:** one scrollable page —
>   company header and description, full canvas with content, value chain, org map — designed as
>   a reveal the client can be proud of. It **exports as Markdown/text**: the take-home artifact
>   of the diagnostic, and deliberately agent-readable — the seed context for any agent the
>   client builds anywhere. This export is the entry-tier deliverable of the offer ladder.
> - **Intake is stop zero on the surface** (it was already stage 1 of the flow): the advisor
>   enters company, URL, contact, engagement type — and can paste **prior correspondence** (an
>   outreach thread, a reply) which the Research pass mines like any other source. "Run research"
>   is the button that produces the Research Brief.
> - **When the bottleneck reveals itself — three moments:** (1) *live signals*: extracted facts
>   matching a throughput link quietly mark their section as a constraint signal during the call;
>   (2) *the computed reveal*: at session end the advisor hits **Run Audit** and the ranked gap
>   picture + constraint hypothesis is computed from all three frameworks, on screen, with the
>   client; (3) *post-call enrichment*: the full-transcript parse can strengthen or re-rank
>   before the report generates. Signals accumulate live; the verdict is computed; the ranking
>   is refined after.
> - **Section-anchored transcript parsing (how one flat transcript routes to the right pages):**
>   each worked unit records a time window (opened → closed); the parser segments by window
>   first, then uses each unit's questions and vocabulary as retrieval anchors for out-of-order
>   content; every extracted fact carries its unit tag (`bmc_section` / chain step / person);
>   unmatched content lands in an **unsorted review queue** in Memory — never silently dropped,
>   never misfiled.
> - **Salesperson-runnable** is a hard design constraint: a trained non-expert drives the session;
>   the template, generated questions, and computed constraint hypothesis carry the expertise.

**Definition:** the Diagnostic Session is a pre-configured, visual, in-call workspace the advisor drives during a live client conversation. It is not a question set — it is the frameworks themselves (BMC first), pre-loaded with a best-in-class (BIC) peer profile, that the advisor walks section-by-section to capture the client's actual state and the delta.

**Outputs of one 60-minute call:**
1. A populated BMC (client actuals, with provenance = "stated on call")
2. A per-section BIC delta score
3. A constraint hypothesis (the section with the largest throughput-relevant delta)
4. A seeded Company Brain (every captured fact becomes a record)
5. The scored report + follow-up email via the existing Tier4flywheel pipeline

---

## Stage 1 — Pre-Call Research Agent

Runs when the advisor enters `company name + URL + contact + audit type`. Target runtime: minutes, not hours. Everything it finds carries a source URL and a confidence level — nothing enters the brain as fact until confirmed on the call.

### Research checklist (what "every useful thing" means, operationalized)

| Domain | What to pull |
|---|---|
| **Identity** | Site, about page, LinkedIn company page, headcount, locations, founding year, ownership signals |
| **Offer surface** | Services/products listed, pricing if public, guarantees, case studies |
| **Customers** | Testimonials, review sites (Google, Yelp, G2, industry-specific), named clients, logos |
| **Voice of customer** | Subreddits/forums/Facebook groups where this business type's customers complain and ask for recs; the top recurring complaints in the category |
| **Competition** | 3–5 direct local/segment competitors; 1–2 category leaders (BIC candidates); their review volume, offers, positioning |
| **Macro forces** | Regulation, labor market, input costs, demand drivers for the vertical; anything with a 12-month horizon |
| **People** | Leadership on LinkedIn, apparent org shape, open job postings (roles being hired = where they're straining) |
| **Tech signals** | Booking/CRM/chat widgets on site, job-posting tool mentions, integrations visible |
| **Digital presence** | SEO position for money keywords, ad presence, social activity, review response behavior |

### Output schema — `precall_brief.json`

```json
{
  "meta": {
    "company": "", "url": "", "contact": "", "audit_type": "ai_discovery | solution_scoping | agent_governance",
    "business_type": "", "bic_template_id": "", "generated_at": "", "researcher": "agent_id"
  },
  "facts": [
    {
      "id": "f-001",
      "domain": "company | customer | offers | sales | operations | finance | tech | macro",
      "bmc_section": "customer_segments | value_prop | channels | relationships | revenue | key_resources | key_activities | key_partners | cost_structure | null",
      "claim": "",
      "source_url": "",
      "confidence": "high | medium | low",
      "lifecycle": "unverified",
      "sensitivity": "public"
    }
  ],
  "voice_of_customer": {
    "communities": [{ "name": "", "url": "", "why_relevant": "" }],
    "top_complaints_in_category": ["", ""],
    "buying_triggers": ["", ""]
  },
  "competitors": [
    { "name": "", "url": "", "tier": "direct | bic", "notable": "" }
  ],
  "macro": [{ "force": "", "direction": "tailwind | headwind", "horizon_months": 0, "source_url": "" }],
  "strain_signals": ["open roles, review-response gaps, stale content — anything suggesting where the constraint lives"],
  "suggested_questions": [
    { "bmc_section": "", "question": "", "why": "targets a low-confidence fact or a BIC delta" }
  ]
}
```

**Key rule:** every `fact` is born with `lifecycle: unverified`. The call is the verification event. This is what makes the module the intake process of the Company Brain standard, not a separate research doc.

---

## Stage 2 — BIC Template

A BIC template is a per-business-type profile of what a top-decile operator looks like in each BMC section, plus the questions engineered to expose the client's delta. **The library of these templates is the compounding asset.**

### Template structure

```yaml
bic_template:
  id: "commercial-hvac-v1"
  business_type: "Commercial HVAC / mechanical contractor ($2–15M revenue)"
  sections:
    - bmc_section: revenue_streams
      bic_profile: >
        40%+ of revenue from maintenance agreements (recurring), not
        break-fix. Agreements priced per-tonnage with annual escalators.
        Service-to-install pull-through tracked as a ratio.
      why_it_matters: "Recurring base smooths seasonality and makes the company sellable."
      delta_questions:
        - "What % of last year's revenue was under a maintenance agreement?"
        - "When an agreement customer needs a replacement, who else do they call?"
      throughput_link: "Low recurring % usually means sales constraint, not capacity constraint."
      evidence_to_capture: ["recurring_revenue_pct", "agreement_count", "pull_through_ratio"]
    - bmc_section: key_activities
      bic_profile: >
        Dispatch runs on tech-utilization %, not first-come-first-served.
        Same-day quote turnaround on service-generated opportunities.
      delta_questions:
        - "How long between a tech flagging a replacement and the customer seeing a quote?"
      throughput_link: "Quote lag is the most common hidden constraint in this vertical."
      evidence_to_capture: ["quote_turnaround_hours", "tech_utilization_pct"]
    # ... one block per BMC section (9 total)
  common_constraints_ranked:
    - "Quote/proposal turnaround (sales throughput)"
    - "Tech hiring & utilization (delivery capacity)"
    - "Owner as single point of estimation (key-person bottleneck)"
```

### Authoring rule

Each section block must have all five fields. `throughput_link` is what turns a nice conversation into a diagnosis: it pre-encodes *what a gap in this section implies about the constraint*, so the constraint hypothesis at the end is computed, not vibes.

**v1 scope: author ONE template completely** (pick the vertical of the next real audit booked). The template format is the product; templates are content.

---

## Stage 3 — In-Call Flow (the delta capture)

**Screen layout:** BMC as the marquee canvas, one section "lit" at a time. Each lit section shows three lanes:

| Lane | Content |
|---|---|
| **BIC** (top) | The best-in-class profile for this section — what great looks like |
| **THEM** (middle) | Pre-call facts (marked unverified) + live capture as the client talks |
| **DELTA** (bottom) | Advisor scores 0–3 as the conversation resolves |

**Delta scale (same 0–3 maturity scale as the memory-readiness audit):**
- **0 — Absent:** the BIC behavior doesn't exist here
- **1 — Ad hoc:** happens sometimes, depends on a person
- **2 — Documented:** a process exists but nothing enforces it
- **3 — Enforced/at-BIC:** systematized; matches or beats the profile

**Per-section loop (≈5 min × 9 sections = 45 min + 15 min open/close):**
1. Advisor shows the BIC profile — *"here's what the best operators in your space do in this box"* (this alone delivers value; the client is getting the peer benchmark)
2. Ask the 1–2 `delta_questions`; suggested questions from pre-call research surface here too
3. Capture answers as facts — each keystroke creates a record `{claim, bmc_section, lifecycle: current, provenance: call/timestamp, stated_by: contact}`
4. Confirm or kill unverified pre-call facts (one tap: ✓ promotes to `current`, ✗ marks `rejected` — both are kept; a rejected public claim is itself intelligence)
5. Score the delta 0–3; flag if this section smells like the constraint

**Close (last 10 min):** the module renders the delta bar chart across all 9 sections and the pre-encoded `throughput_link`s of the worst sections. Advisor and client agree on the constraint hypothesis live, on screen. That agreement — captured — is the first *decision record* in their brain.

**Post-call (automatic):**
- Transcript (Fireflies) parsed against sections to enrich captured facts
- Facts written to the Company Brain with full provenance
- Tier4flywheel generates the scored report + follow-up email
- Proposal seed: constraint + relevant agent/workflow matches from the library

---

## What v1 explicitly excludes

Collapsible multi-framework page, live business-data feeds, deep person-by-person org mapping in-session (leadership-level capture only — the full depth belongs to the Operating Map), governance integration, agent prescriptions beyond a matched list. Those belong to later rungs of the [offer ladder](../05-business.md). v1 = one session type, one framework (BMC), one BIC template, run on three real engagements.

## Build notes

- Frontend: the Meridian/Cascade Mechanical architecture already adopted for Advisor OS; the module is a new screen type, seed-data driven so it doubles as the demo.
- Backend (Jesse): `precall_brief.json` ingestion, fact records table (append-only, per Company Brain standard), delta scores, decision records. Tier4flywheel already owns intake/research/report — the module slots between research and transcript.


## The bottleneck-candidate honesty rule (Matt's question, 2026-08-05)

The amber "bottleneck candidate" that appears on the value chain **before** Run Audit is an
inference, and the product must say so. Rules:

- A candidate is raised only when pre-call evidence exists — public signals (reviews, job
  posts) and intake correspondence. Each candidate cites its signals. Driftline's cites two:
  reviews ("slow to get samples") and the founder's own outreach email.
- A candidate is a **hypothesis the call tests**, never a verdict. Run Audit computes the
  verdict from what the session captured (scores + signals); the candidate merely says where
  to press.
- **No signal ⇒ no candidate.** A company with a thin public footprint simply starts without
  one — the diagnostic still finds the constraint from the call itself. The candidate is a
  head start where data exists, not a requirement. This is the answer to "what about startups
  without enough data": the constraint comes from the conversation; the candidate only ever
  came from luck of the public record, and the UI never fakes one (never-invent-a-number,
  ADR-0009).
