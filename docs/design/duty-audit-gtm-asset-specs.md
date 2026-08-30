# Design specs — Duty Audit go-to-market assets

**Status:** Draft for Claude Design, 2026-08-29.
**Source of truth:** `docs/ideas/duty-graph-thesis.md` (the framing), the Duty Graph explainer
artifact (the diagram language), `docs/demo/design-direction.html` (house style).
**Scope:** four assets — (1) the Duty Audit offer one-pager, (2) a LinkedIn diagram-card set,
(3) the Two-Graphs Report template (the audit deliverable), (4) the Duty Audit landing page.
All four must read as one campaign.

---

## 0. Shared design system (applies to every asset)

**Palette** (from the Instinct/Pedigree system — do not invent new hues):
- Ground: warm paper `#F7F6F2` (light) / deep pine `#101917` (dark)
- Ink: `#1C2422` / `#E8EBE7` · Muted: `#5C6B67` / `#93A29D`
- Accent — the duty graph, always: verdigris `#0E7C6B` (dark ground: `#3FA893`)
- Counter-color — the old way / drift, always: `#A8402F` (dark: `#D07358`)
- Amber is reserved elsewhere in the brand; never use it.

**Type:** Spectral (display serif — light 300 for big statements, medium 500–600 for section
heads), Public Sans (body/UI), IBM Plex Mono (data, labels, provenance stamps, stat callouts).

**The visual signature — non-negotiable, on every asset:** the **two-graphs mark**.
Containment, not counting — it is a mark, never a unit chart or waffle grid of squares.
LEFT (the old way): one large rounded rectangle, drift-red outline, interior mostly EMPTY,
with a single small solid verdigris block sitting low inside it; the hollow red interior is
the unjustified surplus. RIGHT (the duty graph): a small verdigris-outlined rectangle
fitting snugly around that same solid block, with one small dashed verdigris tab extending
past where the red boundary would sit (shadow reach). The claim must live in the
silhouettes — big hollow red vs. small snug green — and remain legible at 120px wide with
all text removed. Labels at most three mono numbers: "23 held · 6 justified · +2 unmet."
A waffle/unit-grid rendering of the same data is permitted ONLY as an interior report chart
(where counting is the point); it is never the mark on covers, cards, or footers.

**The naming trio (canonical — use these names consistently, all under dutygraph.com):**
- **The Duty Graph** — the concept and the data asset (the brand; the domain)
- **The Duty Audit** — the service that builds one (the engagement)
- **The Duty Ledger** — the artifact delivered and the screen the product renders (the
  thing people see; lives at dutygraph.com/ledger — no separate domain)
Concept → method → deliverable; each name explains the others. "Ledger" is deliberately an
accounting word: rows, entries, nothing hidden — pre-loaded with the right connotations for
a SOX/controls audience.

**Voice:** compliance-literate, plain, confident, zero hype. Words we use: duty, answer for,
attested, provenance, recertification, evidence. Words we never use: revolutionary, cracked
the code, AI-powered, guardrails, disrupt. The claim is always "everyone is governing agent
*identity*; nobody has mapped agent *authority* — here is the method," never "we solved
governance."

**Fictional-data rule:** any depicted numbers, people, or companies are fictional seed data
(Cobalt Industrial Supply Co., Dana Okafor) or explicitly labeled "illustrative." Never a
real client's data or name. Real *system* names (Oracle, Saviynt, Entra, ServiceNow) are
fine as category references.

---

## 1. The Duty Audit — offer one-pager

**Format:** single page, print-first (US Letter portrait, PDF-ready), light theme committed.
**Audience:** a CIO/CISO/IAM lead or internal-controls leader, 60 seconds of attention,
often forwarded to a boss. **Job:** make a fixed-scope audit feel easy to say yes to.

Layout, top to bottom:
1. **Masthead:** "The Duty Audit" in Spectral light, with the two-graphs mark small at right.
   Eyebrow (mono, uppercase): "A fixed-scope engagement · Tier 4 Intelligence."
2. **The one-sentence hook** (serif, ~1.4rem): "Your access model is safe only because
   people never use most of what they're granted. AI agents will use all of it."
3. **What you get — three columns**, each headed by a mono label:
   - THE MAP: your department's entitlement graph vs. its duty graph, side by side
   - THE DELTAS: grants no duty justifies · duties no grant covers · duty-level SoD
     conflicts — quantified
   - THE BASELINE: an attested Authority Baseline, the artifact agent governance compiles
     from (and the input your auditors will ask for)
4. **How it runs — horizontal 4-step strip** (this is a real sequence; numbered markers are
   earned): Roster in (CSV, no integration) → Mapping sessions (structured interviews,
   ~2 weeks) → Compilation (duties → tasks → scopes, provenance on every assertion) →
   The Two-Graphs Report, presented to your team.
5. **Scope guardrails box** (thin outline, mono): one department · 2–4 weeks · fixed fee ·
   document-and-interviews engagement — nothing installs, no production data touched.
   (These guardrails are the procurement dodge; give them visual weight.)
6. **Footer:** contact, and one quiet line: "The audit's baseline is the input to
   agent-governance pilots we run separately." No hard sell of the platform.

Include a small illustrative two-graphs mark with fictional numbers (23 → 6+2) beside
section 3. Whitespace generous; this must feel like a professional services document, not
a SaaS flyer.

---

## 2. LinkedIn diagram-card set (6 cards)

**Format:** 1200×1200 square, designed to also crop acceptably to 1200×628. Light theme,
committed (LinkedIn feed is white; dark cards look like ads). Each card: one claim, one
diagram, one mono footer strip with "The Duty Audit · Tier 4 Intelligence" and the small
two-graphs mark as the recurring badge. Max ~20 words of copy per card — the post text
carries the argument, the card carries the picture.

- **Card 1 — the flagship (two-graphs mark, full size).** Headline (serif): "One person.
  Two graphs. They disagree." Sub (mono): "23 granted · 6 justified by duty · 2 duties
  no grant covers." This is the anchor image reused across the campaign.
- **Card 2 — the inversion.** Split panel: left, human figure beside a tall stack of 23
  grant blocks with only 6 shaded ("uses 6"); right, agent glyph beside the same stack
  fully shaded red ("uses 23"). Headline: "Your access reviews are safe because people are
  lazy. Agents aren't."
- **Card 3 — the accumulation flow.** Simplified version of the explainer's four-inflows
  diagram (roles, birthright, tickets, drift → one bloated set). Headline: "Nobody designed
  your access model. It accumulated."
- **Card 4 — SoD moves upstream.** Three-step timeline with the check marker sliding left:
  detected after grants (old, red) → checked at request (better) → caught at the duty
  (verdigris, circled). Headline: "Catch the conflict before the access exists."
- **Card 5 — the crossing.** Compact version of the department-shaped vs duty-shaped role
  diagram: the dashed red workaround arrow vs the one verdigris duty bar crossing three
  department columns. Headline: "Real work crosses departments. Your roles don't."
- **Card 6 — the auditor's question.** Typography-only card, serif, big: "Can you prove an
  AI agent acted inside its approved scope — within 48 hours?" Small verdigris footer:
  "The Duty Audit answers in one."

---

## 3. The Two-Graphs Report — deliverable template

**Format:** multi-page HTML report template (print-clean to PDF), populated here with the
fictional Cobalt AP-department seed and "ILLUSTRATIVE" watermarked on every data page.
**Audience:** the buying team AND their boss — it will be forwarded upward, so page 1 must
stand alone. **Job:** be so concrete that a reader asks "what does ours look like?"

- **Page 1 — Executive summary.** Client-department header (fictional), date, engagement
  scope chip. The two-graphs mark rendered LARGE with this department's numbers. Three
  stat tiles (mono, tabular numerals): "217 grants no duty justifies" (drift-red) ·
  "14 duties running on workarounds" (verdigris) · "9 duty-level SoD conflicts" (red).
  One serif paragraph of findings. Nothing else.
- **Page 2 — The entitlement graph.** Table of the department's roles with drift
  decomposition per person (a horizontal stacked bar per row: justified core in verdigris,
  surplus in dashed red), sources of accumulation labeled.
- **Page 3 — The duty graph.** The attested duty inventory: duty → tasks → compiled scopes,
  each row carrying provenance (who attested, when, next recert — mono stamps). Cross-
  department edges rendered as the explainer's crossing motif.
- **Page 4 — The deltas.** Two facing lists: "Revoke-candidates" (grants with no justifying
  duty, grouped by source) and "Shadow reach" (duties met by exports/email today, each with
  its proposed explicit edge and owner).
- **Page 5 — Duty-level SoD.** Conflict pairs at the duty level with the note "no entitlement
  collision exists yet — this is caught upstream," plus mitigating-control suggestions.
- **Page 6 — What this baseline unlocks.** One restrained page: the Authority Baseline as
  the compilation source for agent scopes; the agent-readiness statement ("under your
  current model, an agent granted to this team inherits N unjustified capabilities");
  next-step line for the governance pilot. Quiet, not salesy.
- Every page footer: hash-style provenance stamp (mono): "compiled from 14 attested mapping
  sessions · generated {date} · Tier 4 Intelligence."

---

## 4. The Duty Audit — landing page

**Format:** single scrolling page, both themes, responsive. **Audience:** LinkedIn
click-throughs. **Job:** one action — request an audit slot (mailto/calendar link is fine
as placeholder). Secondary action: download the Non-Human Identity Control Matrix workbook
(lead magnet; placeholder link).

Section order:
1. **Hero:** the two-graphs mark animated once on load (the drift surplus draws in dashed
   red, then the duty graph resolves in verdigris — respect `prefers-reduced-motion`).
   Headline (Spectral light, big): "Map what your people answer for. Before your agents
   find out what they can touch." One CTA button.
2. **The problem strip:** the accumulation diagram (Card 3's) with three short serif lines.
3. **The method:** the 4-step strip from the one-pager, expanded one sentence each.
4. **The deliverable:** page-1 of the Two-Graphs Report shown as a framed artifact
   (screenshot-style card, slightly rotated ~1°, ILLUSTRATIVE badge visible).
5. **Who it's for / guardrails:** the scope box (one department, 2–4 weeks, fixed fee,
   nothing installs) — verbatim from the one-pager so the campaign rhymes.
6. **The stakes card:** Card 2's inversion diagram + the 48-hour question as a pull quote.
7. **Lead magnet band:** the workbook offer, one line, mono button.
8. **Footer:** Tier 4 Intelligence, quiet link to the Duty Graph explainer for readers who
   want the full argument.

No testimonials (none exist — never fabricate), no logo walls, no fake urgency. The
credibility device is specificity: real method steps, a real-looking (fictional-data)
report, and the recurring mark.

---

## 5. The Tangle and the Ledger — signature scene (org chart → duty graph)

**Status: designed and prototyped** (v2 — replaced the Angiogram concept after review: curved
converging vessels read as spaghetti; the winning forms are rectilinear). The scene is a
BEFORE/AFTER pair; the argument is the gap between the two panels.

**BEFORE — "The Tangle."** The conventional org chart, crisp and instantly recognizable,
with the real cross-department work drawn OVER it as a deliberate mess of thin crossing
curves (muted verdigris ~50% opacity; three dashed drift-red lines = access with no duty
behind it). The mess is the point: caption "Every line is real work or real access. None of
it is on the chart." This is the problem statement, so it is ALLOWED to be tangled — it is
the only place in the brand where tangle is permitted.

**AFTER — "The Duty Ledger."** The same duties re-drawn as ROWS. Departments become columns
(mono headers with the people listed beneath); each duty is one clean horizontal rounded
bar spanning exactly the columns it touches, carrying: an owner chip (left), the duty name
in mono, a solid dot at each column it touches with the system scope labeled beneath
(erp.vendor.create, bank.acct.read...), an attestation stamp right-aligned ("✓ attested ·
recert 12-01"), and — on the hero row only — a docked AGENT diamond. Below a divider, the
FINDINGS band: dashed hollow drift-red bars for access with no duty behind it, each with a
disposition ("raw grant · revoke by 09-15"). Everything rectilinear, tabular, scannable —
and deliberately product-shaped: the ledger is what a Pedigree screen looks like.

**Bridge line between panels:** "same duties, re-drawn." **Headline:** "The work didn't
change. The map did." **Closing statement (canonical plain-language phrasing — never use
the "duties < entitlements" math notation in any asset):** "Access with no duty behind it:
revoke it. Duties with no access behind them: govern them."

Prototype exists as a published artifact; use it as the geometry reference. The BEFORE
panel alone is a usable LinkedIn card ("none of it is on the chart"); the AFTER panel alone
doubles as the product-teaser card; the stacked pair is the landing-page hero.

## 6. The Duty Ledger — canonical deliverable & dashboard surface

**Status: designed and prototyped** (interactive artifact exists; use it as the reference
for both the campaign "after" panel and the product dashboard). This is the settled visual
form of the duty graph — the same artifact at three refresh rates is the entire offer
ladder made visible.

**Form:** people down the left rail (name, title, home-department tag); departments as
columns with their people listed under each header; every duty one horizontal bar in its
owner's band spanning exactly the columns it touches. Solid border = standing duty (recert
chip); dashed border = ephemeral duty (◔ expiry chip). **Scope touchpoints are ringed
target dots on the bar's bottom edge** — access is drawn only at the dots, never along the
whole bar (a bar may cross a department without touching it: CONTRACT.RENEW crosses
Finance, dots only at Procurement and Legal). ◈ AGENT chip when an agent is docked. Click
a bar → detail: tasks classified delegatable / approval-required / not-delegatable,
compiled scopes per department, provenance (attester, notary) and lifecycle consequence.
Findings band below a divider: dashed drift-red bars, each with a disposition. The legend
line to preserve verbatim: "scope touchpoint — the duty draws access only at the dots,
not along the whole bar."

**The join architecture (the honest one-liner for any technical room):** the Ledger is a
JOIN. The access half (people, entitlements, findings candidates) comes from the
customer's systems — IdP/Entra, IGA/Saviynt exports or APIs, ITSM, HR roster. The duty
half CANNOT come from any system — no system of record holds duties; that is the thesis —
it comes from the mapping sessions (the Duty Audit). **The findings band is the anti-join:
every grant with no matching duty falls out automatically.** Drift is the remainder, not
a hunt.

**Three-phase delivery (the offer ladder as refresh rate):**
1. **Static (the Duty Audit):** access side arrives as routine exports (IGA entitlement
   report, directory dump, HR CSV — the same files auditors already receive; no
   integration, no vendor review); duty side from mapping sessions. Output: a static
   Duty Ledger. Deliverable with what exists today.
2. **Refreshing (pilot entry):** one read-only IdP Graph pull; the access half updates
   itself; the ledger becomes a regenerating report.
3. **Live (the product):** IGA API import in pilot scope; creation-time SoD reads the
   customer's real rule sets; the Ledger is the tenant-resident dashboard.
The customer never buys a leap of faith — they buy a static document and watch it start
breathing.

## Build order & reuse

1. Card 1 and the one-pager first (they share the mark — settle its exact geometry there).
2. Landing page (reuses one-pager sections + cards).
3. Report template (largest; reuses everything).
Diagram geometry can be lifted from the Duty Graph explainer artifact — proportions and
color roles are already settled there.
