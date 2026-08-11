# Wesco boss-demo build plan

**Status:** build plan · 2026-08-11 · from Matt's call with Ryan Lougheed (IAM/compliance,
Wesco) — the call where Ryan confirmed: budget submitted (2 of 3 approvals passed, decision
expected in 2–3 weeks), the internal team prefers us over the competing vendor, a PwC SOX
audit is actively surfacing "what are we doing with AI" (access control + segregation of
duties for **non-human accounts**), and the next milestone is a demo to **Ryan's boss** after
one more prep call with Ryan. Ryan is sending formal use cases in Wesco terminology this week.

Companion to the [design-partner brief](wesco-design-partner-brief.md) (strategy, talk
track, honest-claims table). This doc is the **what-to-build**, sequenced against the
boss-demo date. Standing rules apply: Wesco never appears in demo material
(fictional-company rule), amber = constraint only, docs-only repo (ADR-0008).

---

## 1 · What the 8/11 call added (the demo spec, in Ryan's words)

Ryan described the boss-demo scenario almost screen by screen:

> "This is Ryan's access to Oracle XYZ as a human — no conflicts. He creates the bot over
> here — and **now** there's conflicts and violations. How do we manage that?"

Decomposed, the call gives us six requirements the current demo doesn't yet show:

1. **Saviynt is the rule source, not us.** Wesco's SoD rules, roles, and rulesets live in
   Saviynt. Ryan explicitly asked: *don't reinvent the wheel — bring those rules in and
   evaluate the agent against them, matched to the requester.* If the bot's privileges
   exceed the requester's → **violation flag**.
2. **Their approval chain today is four gates:** requester → requester's manager → role
   owner → internal controls (SoD check, Stephen's team) → IAM provisions. Our story:
   the compiler runs the first three as automatic checks with citations; the notary is
   the one remaining human gate. (Never say their work is unnecessary — say the queue
   now holds only decisions that matter.)
3. **Mitigating controls are the exception path.** When a violation must stand for the
   agent to do its job, internal controls tags a **mitigating control** from a library
   they maintain. This is Stephen's world and currently missing from our flow entirely.
4. **The violation conversation.** Ryan asked verbatim for "a chat back and forth …
   asking for something you don't have permission for, and the bot coming back and giving
   you an error flag" — plus the follow-up: *resubmit your request with less application
   access.*
5. **Scope phase 1 to the 8 SOX-relevant applications** (Oracle + financial-reporting
   apps), not 22,000 employees. Monitor non-human accounts in those apps; compare every
   bot's privileges to its owner's.
6. **Fleet visibility across builders.** Copilot for everyone, Copilot Pro for directors+,
   Studio for a handful, and an AI team building Claude/ChatGPT bots by ticket — with *no
   visibility into who's asking* and no answer to "who says you don't need that bot?" or
   "somebody leaves — what happens to their bot?" Our roster must show **runtime/vendor
   per agent** (Copilot Studio / Claude / ChatGPT), the AD-linked owner, guardrails, and
   lifecycle.

Explicitly **out of the boss demo**: the upstream constraint/diagnostic story. Ryan was
direct — "I get that, but that's outside my space." It stays in Instinct; it does not get
airtime in this room.

## 2 · How the logic works underneath (what we're actually claiming)

The demo simulates; this is the real mechanism it depicts, in `advisor-os` backend terms
([docs/07-backend.md](../07-backend.md)) — so every demo beat is an honest rendering of
the architecture, not theater:

- **Connectors are ingest pipelines into the Company Model.** Saviynt rulesets + role
  definitions + user entitlements, ServiceNow request/HR events, and Active Directory
  identities are ingested as **versioned model records with provenance** — exactly how the
  governing corpus already works (Signet's memory *is* the Company Model). A ruleset
  update is a record change → staleness cascade over every attestation citing it
  (ADR-0009 mechanic).
- **The compiler's evaluation is a join, not a vibe.** Proposed manifest scopes are
  evaluated against (a) the requester's entitlement ceiling (Saviynt/AD holdings), and
  (b) the applicable SoD rulesets. Each verdict — keep / auto-trim / violation /
  escalate — is a **policy-decision record** citing the rule ID and the entitlement rows
  it was derived from. Deterministic, versioned, re-derivable: the auditor tests the
  derivation once.
- **Violations fork three ways:** auto-trim (scope removed, shown, explained) →
  resubmit-narrower (the chat beat) → **accept-with-mitigating-control** (notary tags a
  control from the library; the control ID, owner, and test frequency bind into the
  attestation hash). That third path is new mechanism to specify.
- **Agents get non-human identities linked to owners.** Each issued agent maps to a
  service-principal-style identity whose owner comes from AD. Leaver/mover events
  (ServiceNow HR feed) hit the owner → staleness cascade → revocation task. Honesty rule
  stands: we mark stale and open the task; we don't yet revoke in Entra.
- **Enforcement posture (unchanged from the brief):** Signet is the authoritative record
  of approved authority + a detective/attestation control; preventive enforcement rides
  their existing PEPs. Volunteer this before they extract it.

In the demo, "Saviynt," "ServiceNow," and "Active Directory" render as **connected
sources in the governing-corpus panel** with seeded JSON payloads standing in for the API
pulls (Saviynt exposes REST APIs for rulesets/entitlements; AD via Graph; ServiceNow via
table API — named on the architecture slide, not faked as live).

## 3 · Build items (ranked, superseding the brief's §3 order where they conflict)

| # | Item | What it shows | Notes |
|---|---|---|---|
| 1 | **Enterprise SOX seed** — fictional industrial distributor cast (e.g. "Meridian Supply Co."): finance analyst requester, manager, role owner, internal-controls manager, IAM notary; 8 seeded SOX apps (fictional Oracle-ish ERP + financial-reporting apps) | The room sees their own org shape, never Driftline coffee in a SOX conversation | Was brief item 1; the Signet seed seam is the documented retarget path (v5.1 pattern). Use **placeholder tokens** for app names, rule IDs, role names so Ryan's terminology doc swaps in cheaply |
| 2 | **Human-vs-bot SoD screen** — the boss-demo centerpiece: left = requester's human access profile (roles, entitlements, *no conflicts*); right = proposed bot manifest; run evaluation → violations light up with Saviynt-style rule IDs; three exits per violation (trim / resubmit / mitigate) | Ryan's exact "no conflicts → now there's conflicts" beat; "manage non-humans the way we manage humans" | New screen; the one thing that must exist before the prep call |
| 3 | **Violation chat beat** — requester asks for scope exceeding their privileges; compiler replies in-thread with the violation flag, the rule cited, and the two honest exits (narrower resubmit / escalate for exception) | Ryan's verbatim ask; also demos the requester surface staying plain-language | Extends the existing Signet thread; second half of the same scenario as item 2 |
| 4 | **Mitigating-controls library** — seeded control library (ID, description, owner, test frequency); notary tags a control on an accepted violation; the tag binds into the attestation and surfaces in the Audit Register record | Stephen's team sees their own workflow; the exception path stops being a gap | New mechanic — also add to the Signet spec (v0.3 candidate alongside staleness) |
| 5 | **Approval-chain compression view** — their four gates rendered as auto-check rows (manager ✓ cited, role owner ✓ cited, SoD ✓/flag cited) above the single notary ruling | "Approve in minutes, not three gates and meetings" — without telling IAM their job is gone | Cheap: it's a rendering of PDP records the compile already produces |
| 6 | **Fleet visibility on the roster** — runtime/vendor chip per agent (Copilot Studio / Claude / ChatGPT), AD-linked owner, guardrail summary, kill switch, lifecycle state; filter by the 8 SOX apps (filter-by-system chips already exist — reseed) | Answers "no visibility into who's asking the AI team," the vendor-mix reality, and the auditor's "show me every agent touching Oracle" | Mostly reseeding + one chip row on existing surfaces |
| 7 | **Leaver event → stale cascade → revocation task** on the enterprise seed | "Somebody leaves — what happens to their bot" answered live, with the honest revoke-vs-request distinction | Was brief item 5; Ryan re-raised it unprompted |
| 8 | **Privileged-creator twist** — re-run the same request as an admin; compiled scope comes out *smaller* than the entitlement ceiling | The anti-Entra/Saviynt moment: duty-compiled beats ceiling-capped | Was brief item 2; cheap on top of the compiler; keep |
| 9 | **Register relabel + stopwatch** — COSO / SOC 2 CC6–CC8 section labels, export timestamp, "generated in N seconds," one honest exception left visible | The 48-hour closing moment | Was brief item 7; presentation-layer only |

Dropped/deferred from this cycle: real Entra read (brief item 4 — keep only if trivially
achievable), blind-spot map, tamper demo, working-paper export (hold for the security
review / later call), notary onboarding flow.

## 4 · Demo packaging — recommendation

**Build a second assembly target, `wesco-demo.html`, rather than growing the Instinct
demo.** Same layer architecture and design system; enterprise seed; trimmed journey that
opens where Ryan's room lives — Agent Builder → SoD screen → Roster → Audit Register —
with no diagnostic/constraint stops on the rail. Rationale: Ryan told us the upstream
story is outside his space; his boss gets a demo where every stop answers a question she
already has. The Driftline demo stays intact for Instinct-proper prospects (the two-seed
approach the brief already endorses). The alternative — a seed toggle inside the one
demo — saves assembly work but puts coffee-roaster stops one mis-click away from a SOX
room; not worth it.

## 5 · Sequencing

- **Phase A — now, before Ryan's use-case doc lands:** items 1–3 (enterprise seed,
  SoD screen, violation chat), built with placeholder terminology tokens.
- **Phase B — when the doc arrives:** terminology pass (Ryan: "align this to the
  terminology that we use so it makes more sense to others"); reshape the scenario to his
  written use cases; items 4–6. Then the **prep call with Ryan** as the dry run.
- **Phase C — boss-demo polish:** items 7–9, presenter notes per the brief's §5 script
  beats, and the one-page PDP/PEP architecture diagram (still required, still not a build).

**Risks:** (1) building scenario detail before Ryan's doc — mitigated by the token
approach; (2) the boss is "she" with "a ton of questions" — the brief's §2 honest-claims
table is the answer sheet, rehearse it on the prep call; (3) timeline unknown until Ryan's
doc lands — Phase A is safe to start regardless.

## 6 · Status — standalone demo shipped 2026-08-11

[`docs/demo/wesco-demo.html`](../demo/wesco-demo.html) covers items 1–7 and 9 of §3 in a
single hand-written file (not assembled from the Instinct demo's layers): enterprise seed
(Meridian Supply Co.), violation chat beat, human-vs-bot SoD screen with the
mitigating-control path, privileged-creator twist, four-gate compression + notary signing,
fleet roster with vendor chips / SOX-app filter / kill switches / leaver cascade, and the
COSO / SOC 2-labelled register with stopwatch + evidence-packet export. Terminology is
placeholder pending Ryan's use-case doc. Packageable: one file, fully offline.

## 7 · The free MVP (Jake's give-to-get play) — recommendation

Context: budget decision lands in 2–3 weeks; PwC SOX audit is active *now*; Ryan's stated
pain is **visibility** ("I don't have visibility into those people that are asking… nothing
that tracks it to this level"). The wedge should serve that pain before the budget exists.

**Ship: the Non-Human Account Register + intake** — a deployable tool where agent/bot
requests are logged (who's asking, for what, which of the 8 SOX apps, owner, runtime,
expiry) and existing bots are inventoried, producing the audit-ready register and an
evidence-packet export on demand.

Why this and not the full compiler:

- **Zero integrations required.** Anything that wants Saviynt/AD/ServiceNow API access
  triggers Wesco's vendor-security review — months, and unwinnable for a free tool. A
  register needs none; SoD pre-checks ride on **file imports** (Saviynt ruleset / user
  entitlement CSV exports Ryan's team can already pull) — real checks, no connection.
- **Client-side / tenant-resident by construction.** Built so data never leaves their
  environment (local-first app or static deploy in their tenant) — the security-review
  answer is "nothing to review."
- **It serves the PwC audit this quarter.** The register *is* the artifact the auditors
  are asking about (non-human account inventory, ownership, access). Ryan gets something
  to show PwC before he has budget — that's the good-faith value.
- **It seeds the paid product.** Every record entered is data the full Signet compiler
  imports on day one of the paid engagement; switching vendors means abandoning their own
  register.
- **Guardrail (brief §4):** a free *tool* is fine; a free *pilot* is not — no internal
  owner. Give the tool with a written scope, a named owner (Ryan), and an explicit
  graduation path so it stays a wedge, not a support burden.

Build shape, if approved: v0 = intake form + register + register/packet export +
CSV-import SoD pre-check (requester entitlements vs requested scopes → violation flag).
That last piece is the compiler's first real vertical slice, proven on their own data.

## 8 · Decisions needed from Matt

1. Approve the separate `wesco-demo.html` target (vs a seed toggle in the one demo).
2. Name the fictional enterprise cast/company (placeholder: Meridian Supply Co.).
3. Confirm dropping the real-Entra read from this cycle unless it's a same-day win.
4. Whether the mitigating-controls mechanic also goes into the Signet spec now
   (recommended: yes, alongside staleness as v0.3).
