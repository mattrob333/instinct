# Design spec — Agent Access Request & SOD Dashboard ("the Ryan demo UI")

**Status:** Draft for Claude Design, 2026-08-29
**Source of truth:** `docs/partners/wesco-design-partner-brief.md`, Wesco engagement handoff (Ryan's stated requirements 1–10, demo §8), ADR-0013.
**What this is:** the one screen-set that has never been mocked up — the IAM-facing dashboard where a person requests an agent, SOD is checked *at creation time* against the incumbent rules engine, and human + agent violations appear in **one view**. This is the interface layer; Saviynt stays the rules engine. Signet (already built) plugs in as the approval step.

---

## 1. Product frame (give the designer this context)

- **Users:** IAM analysts and internal-controls staff at a large public enterprise (SOX audit live, Big-4 auditors in the building). They live in Saviynt, ServiceNow, and Oracle today. This tool must feel like a calmer, faster sibling of those systems — enterprise IAM, not a startup dashboard.
- **Core promise:** "One system." Human access and agent access, human SOD violations and agent SOD violations, side by side in the same tables, same vocabulary, same mitigating-control workflow the controls team already uses.
- **Non-negotiable rules encoded in the UI:**
  1. Rules are **imported from Saviynt**, never authored here. Every rule chip shows its Saviynt rule-set ID and a "synced from Saviynt · 2h ago" provenance stamp.
  2. **Authority ceiling:** an agent can never exceed its owner's access. The UI always renders agent scope *inside* the owner's scope, visually.
  3. **SOD checked at creation time** — prevention, not detection. The violation appears *in the request flow*, before anything is provisioned.
  4. **Approvers can return a request with less access** (partial approval), mirroring Signet's Keep / Narrow / Deny.
  5. **Exceptions carry mitigating-control tags** from the controls library — never a bare "override."
  6. **Owner lifecycle:** when an owner moves or leaves, their agents never die silently — transfer / suspend / retire, with a task trail.
  7. Phase-1 scope chip visible throughout: "8 SOX applications" — the tool is deliberately narrow.
  8. Every state change writes to a hash-chained ledger; an "Evidence" affordance is never more than one click away (the 48-hour auditor question, answered in seconds).

**Seed data:** fictional company **Cobalt Industrial Supply Co.** (per demo rules — never real-company data). Real *system* names are fine and expected: Oracle EBS, Saviynt, ServiceNow, Entra. Fictional cast: **Dana Okafor** (IAM analyst, requester), **Priya Vance** (IAM lead / notary), **Marcus Webb** (internal controls, mitigating-control library owner), **T. Alvarez** (role owner, Oracle AP).

---

## 2. Screens (5)

### Screen A — Access Overview (the "one view")

The landing page. A single identity-centric table of **principals** — humans and agents interleaved, distinguished by a type glyph, never segregated into tabs.

- **Header row:** org/app scope selector (default "Oracle EBS · SOX scope"), phase chip ("8 SOX apps"), Saviynt sync status, global search.
- **KPI band (4 tiles):** Open SOD violations (split human / agent), Agents active vs. humans, Requests awaiting approval, Evidence freshness ("register current as of 12:04").
- **Principal table columns:** Principal (avatar/glyph + name; agents show "▸ owned by {human}" indented under their owner — the ceiling made visual), Type, Roles (Saviynt role chips), Apps, SOD status (clean ✓ / violation ● with count / mitigated ◐ with tag), Last attestation, Actions.
- **Key interaction:** expanding a human row reveals their agents nested beneath, each agent's scope rendered as a subset bar of the owner's scope bar. An agent scope bar can never be drawn longer than its owner's — that constraint IS the product thesis, make it visually unmistakable.

### Screen B — Request an Agent (creation-time SOD)

A 3-step flow launched from "Request agent" — modeled on the Saviynt request chain the enterprise already knows (requester → manager → role owner → controls SOD check → IAM provisions), shown as a persistent stepper.

- **Step 1 — Basis:** requester picks the responsibility/tasks the agent will carry (from their own responsibility set — you can only delegate what you hold). Right rail shows the requester's current access: roles, apps, and a "your ceiling" scope bar.
- **Step 2 — Compiled scope:** the system compiles requested tasks into concrete scopes (e.g. `oracle.ap.invoice.read`, `oracle.ap.match.write`). Each scope line shows: source task, ceiling check (✓ within owner's access), and **live SOD evaluation** against imported Saviynt rules.
- **Step 3 — SOD result (the demo's money moment):** when a combination trips a rule (e.g. `vendor-create` + `approve-payment`, rule `SAV-SOD-114`), the flow does NOT fail. It renders a **violation panel**: rule ID + plain-language rule text, the two conflicting scopes highlighted red, and three paths — (a) **Remove a scope** (one-click narrow, re-evaluates instantly), (b) **Request exception** → opens mitigating-control picker from Marcus's library (each control: ID, description, owner, review cadence), (c) **Submit as-is for controls review**. A subdued footnote: "This check ran before provisioning. Nothing was created."
- Submitting hands off to the approval chain — Signet renders the notary step (existing component; approver can Keep / Narrow / Deny per scope; a narrowed approval returns to the requester as "approved with less access," diff shown).

### Screen C — Violations & Exceptions

The controls team's working view. One queue, humans and agents together, filterable by app, rule, type, status.

- **Columns:** Rule (Saviynt ID + name), Principal (human or agent — glyph), Conflicting entitlements, Detected/Prevented (badge: "prevented at creation" is the badge we want the auditor to notice), Status (open / mitigated / risk-accepted / resolved), Mitigating control tag, Age.
- **Detail drawer:** full rule text, the entitlement pair, history timeline (each entry hash-stamped), mitigating-control attachment with its own attestation, and — critically — a **provenance strip** noting the state was written by this system and cannot be silently reopened/closed/moved (the incumbent's known failure mode; never name it as a competitor jab in-UI, the stability speaks for itself: "state changes require an actor + reason; 0 unexplained transitions").

### Screen D — Lifecycle Events (movers & leavers)

- **Event feed:** owner role changes and departures, each expanding to the blast radius: "Dana Okafor → role change (M-77): 2 owned agents affected, 4 derived approvals stale."
- **Per-agent disposition card:** three big actions — **Transfer** (picker constrained to people whose own access covers the agent's scope — the ceiling re-checked at transfer), **Suspend** (with review date), **Retire** (teardown policy shown: delete agent, retain log). A countdown chip: "auto-suspend in 14 days if unresolved" — the agent never dies in silence.

### Screen E — Evidence Drawer (global, not a page)

A right-side drawer summonable from any row (⌘E / "Evidence" button): renders that principal's or violation's slice of the audit register — pedigree entries, approvals with signer + key, refusals as PDP records, chain-verify status ("3/3 links valid · tamper check PASS"), and export (auditor pack, PDF/CSV) with a generation timestamp ("generated in 38s"). This is the 48-hour question answered from anywhere in the app.

---

## 3. Demo choreography the screens must support (Ryan's §8, beat by beat)

1. **Screen A:** open on the requester (IAM analyst persona) — show her human access to Oracle EBS. SOD status: clean ✓.
2. Expand her row — no agents yet, no conflicts. Point at the ceiling bar.
3. **Screen B:** she requests a bot for AP invoice work; show the compiled roles/rules inherited from Saviynt.
4. **Step 3 fires:** the bot's compiled scope *does* trip `vendor-create + approve-payment`. Violation panel renders — same rule ID and language Saviynt uses for humans.
5. **Resolve it the way Saviynt would for a human:** attach mitigating control / narrow scope → Signet approval (partial) → back to **Screen A** where the agent now nests under its owner, status ◐ mitigated, and **Screen E** shows the whole thing as evidence.

Design every screen so this five-beat walk needs zero navigation detours.

---

## 4. Visual direction

- **Reuse the Instinct design system** (`docs/demo/design-direction.html`, published design-direction artifact): its tokens, type, and spacing are the house style; Signet-dark is the sibling this must sit beside without a seam.
- **Density:** IAM-grade tables — compact rows, tabular numerals, generous column headers; this is operated, not read. Summary before detail everywhere.
- **Semantic color, strictly separated from accent:** clean/verified (green family), violation (red family), mitigated/exception (neutral-warm — **not amber**; amber is reserved elsewhere in the system), suspended (grey). Status always encoded as shape + color (✓ ● ◐), never color alone.
- **Provenance as a visual motif:** sync stamps, hash stamps, signer chips — small, mono-typeface, everywhere. The product's honesty is its aesthetic.
- **Both themes** (auditors screen-share in light; IAM lives in dark).
- **Voice:** Saviynt/controls vocabulary — "rule set," "entitlement," "mitigating control," "risk-accepted," "recertification." Never "guardrails," never marketing verbs.

---

## 5. Out of scope for this mockup

- Rule authoring (rules are imported, full stop).
- Runtime enforcement UI (refusals appear only as ledger records in the Evidence drawer).
- The onboarding/responsibility-mapping flow (exists in MiniPedigree; separate surface).
- Any real-company data or names in seed content (fictional Cobalt cast only; real *system* names OK).
