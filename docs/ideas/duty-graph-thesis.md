# The Duty Graph Thesis

**Status:** Proposed strategy, not a decision (no ADR). Captured 2026-08-29 from a working session.
**Relates to:** Authority Baseline schema v0.1, ADR-0013 (enterprise-first pilot posture),
`docs/partners/wesco-design-partner-brief.md`, the delegated-authority-layer proposal
(handoff brief §14, also proposed-not-decided).
**Audience rule:** second-act strategy. One forward-looking slide at most in a buyer
presentation; never part of the compliance-track material sent to an IAM champion.

---

## Claim

Compiling authorization from **duties** (what a person is accountable for) instead of
**entitlements** (what their accumulated grants let them touch) produces a different — and
truer — authorization set. Collected at scale, those compilations form a **duty graph**: the
first truthful, attested map of who is accountable for what across an organization. The duty
graph, not any dashboard built on it, is the durable asset and the moat.

## The two graphs diverge in both directions

**Duties &lt; entitlements — the common case.** Decades of role grants, birthright access,
tickets, and mover drift make nearly every entitlement set a superset of actual duties. Duty
compilation therefore yields a least-privilege map derived from *responsibilities* rather
than from access-log mining. Role-mining tools (SailPoint, Saviynt role engineering) have
attacked this for years from the wrong data source: they mine what people **touched**, which
ratifies drift. Duty compilation records what people are **accountable for**, which is what
the access should have been. This is the compiled-scope-under-the-ceiling story generalized
from one agent to the whole org.

**Duties &gt; entitlements — the revealing case.** Sometimes a duty legitimately implies reach
a person does not hold (e.g. "resolve supplier disputes" implies read access into another
department's CRM), today satisfied by shadow process — a colleague's export, an email chain.
Duty compilation surfaces these as explicit, governable cross-boundary grants, each carrying
its justifying duty, an owner on each side of the boundary, and a recertification cadence.
This is not a violation queue; it is the first visible map of the org's real workflow
topology. Politically double-edged: an audit finding someone must own — powerful with a
champion, radioactive without one.

## Why this redraws role frameworks

RBAC roles are department-shaped because org charts are; every large enterprise has hit role
explosion trying to force workflow reality into them. Duties natively cross departments
("onboard a new supplier" touches procurement, finance, and legal systems). Roles compiled
from duties are therefore **workflow-shaped and cross-boundary by construction**, with the
crossing documented and attested rather than smuggled.

Framed against prior art: this is PBAC/ABAC's promise supplied with the attribute those
frameworks never had. Policy engines could always evaluate "what is this person responsible
for" — no system of record ever held a truthful value for it. The responsibility audit
manufactures that attribute, with provenance per assertion.

Bonus, audit-native: separation-of-duties conflicts become detectable **at the duty level**
("initiates payments" + "approves payments") before they ever manifest as entitlements —
prevention one layer earlier than creation-time checking.

## Duties are dynamic — the graph is a living record

Roles fossilize; duties have lifecycles. **Standing duties** persist as long as the job
exists and carry a recertification cadence, not an end date ("close the books").
**Ephemeral duties** are born and retired as the company changes ("migrate vendors to the
new ERP", "stand up the new warehouse") and carry an expected end at creation: when the
work completes, the duty retires, its compiled scopes retire with it, and agents built on
it wind down by teardown policy instead of lingering. This is the piece the old model has
no slot for — temporary project need becoming permanent grant is precisely where drift
comes from, because revocation is manual and nobody's job. Recording temporariness at
creation makes cleanup automatic and auditable. Reorgs, new lines of business, and owner
changes re-attach or retire duties visibly, each transition landing on the ledger;
staleness is a first-class state with an owner and a due date, not an embarrassment found
at the next audit. The duty graph is therefore not a snapshot but a record that changes at
the speed the company does — which is also why it stays truthful where role frameworks rot.

## Why agents force the question

Humans bridge role-framework gaps with judgment and hallway workarounds; agents cannot. An
agent handed a department-shaped role either fails at the cross-department step or gets
over-granted to survive it. Duty-shaped scopes are plausibly the only authorization model
that works for agents at all. The agent wave therefore forces the role-framework question on
every enterprise — and whoever holds the duty graph is positioned to define the roles that
replace the old ones.

This composes with the layered-stack read of the market (systems of record → workflow →
agent layer → AI interface): if agents become the front end and orchestration lives outside
any single platform, the duty graph is the cross-platform attribute source the authorization
layer runs on.

## The Duty Ledger — the graph's visible form, and the join that produces it

The duty graph's canonical rendering is **the Duty Ledger**: people down the left,
departments as columns, each duty one bar in its owner's band spanning exactly the
departments it touches, scope touchpoints as dots (a duty can cross a department without
touching it), lifecycle chips (standing/recert vs ephemeral/expiry), findings as dashed
red rows. Naming trio: Duty Graph (concept/asset) → Duty Audit (method/service) → Duty
Ledger (deliverable/screen).

Architecturally the Ledger is a **join of two halves from two different worlds**. The
access half is pullable from customer systems (IdP, IGA, ITSM, HR). The duty half is
pullable from nowhere — no system of record holds duties; that is the thesis — it is
produced only by the responsibility mapping. **The findings band is the anti-join**: every
grant with no matching duty falls out automatically; drift is the remainder, not a hunt.

This resolves the deliverable-vs-product question: the audit's static Ledger (built from
routine exports + mapping sessions, no integration), the pilot's regenerating Ledger (one
read-only IdP pull), and the product's live Ledger (IGA API, tenant-resident) are the same
artifact at three refresh rates. The offer ladder is a refresh rate.

## The two-act structure

**Act one — the pilot (decided posture, ADR-0013).** Govern agents. Duties are the
compilation source for agent scopes only. The incumbent rules engine keeps the rules; scope
stays narrow (SOX applications, agents, nothing else). Nothing in act one asks the customer
to change a role, a rule, or a process.

**Act two — the asset (this thesis).** Every governed agent quietly accretes attested duty
records. Months in, the enterprise holds a duty graph no incumbent ever collected — and the
graph, not the screens, is what redefines their role framework when they are ready.
Incumbents can copy dashboards; they cannot retroactively collect a duty graph. This is also
what gives the build-to-buy endgame (handoff §14, proposed) its value: an acquirer buys the
graph and the method that produced it.

## Discipline rails (why act two stays out of the sales motion)

1. **Never sell role re-engineering into a pilot.** "We will redefine your role framework"
   is a multi-year IGA consulting project and the exact scope creep that kills a
   design-partner engagement. Every failed RBAC cleanup the buyer has survived sounds like
   this sentence.
2. **The graph is only as good as its provenance.** Self-reported responsibilities are
   aspirational; entitlements are at least factual. Provenance-per-assertion, IdP
   reconciliation, and quarterly recertification (Authority Baseline v0.1) are what keep the
   duty graph from being a prettier fiction — they are load-bearing, not features.
3. **Duties &gt; entitlements findings need an owner before they need a viewer.** Surface
   cross-boundary reach only where a stakeholder is ready to own the finding.

## Falsifiers — what would weaken this thesis

- Interview-derived duty data proves too noisy to compile from, even with provenance and
  recertification (the graph never becomes trustworthy enough to authorize against).
- Agent frameworks standardize on entitlement-inheritance (agent = subset of owner's grants,
  full stop) and auditors accept it, removing the pressure for duty-shaped scopes.
- An incumbent ships credible responsibility capture at IGA scale before the pilot motion
  accretes a meaningful graph.

## If this graduates from idea to decision

It becomes an ADR (the duty graph as a first-class product asset with its own lifecycle),
plus a schema evolution: duty records gain cross-boundary edges (justifying duty, owning
principal on each side, recertification cadence) in the Authority Baseline.

## Refinement (2026-08-30): authority attaches to the TASK, not the duty

External critique of the first public framing surfaced a missing layer. The chain is:

Person → Role → **Duty** (the outcome someone is accountable for) → **Task** (the unit of
work that fulfills it) → Systems → Scopes → Execution (human or agent).

The duty carries accountability; the **task carries authority**. Permissions attach to the
task because the task determines what access is actually necessary: "Verify supplier bank
information" needs bank.account.read and nothing else — not bank write, not payment
release. This is the conceptual inversion stated cleanly:

- Traditional IAM asks: WHO are you → what role → what access does the role get?
- The duty graph asks: WHAT work is being performed → what task → what systems →
  what minimum authority does that task require?

Consequences now canonical:
1. **One accountable owner, many contributors.** A duty crossing departments has exactly
   one accountable owner; tasks within it are performed by people in other departments or
   by agents. Duty owner ≠ task performer, and the graph must render them distinctly or it
   accidentally implies shared accountability.
2. **Task-level delegation is the agent rule.** An agent never receives a person's
   identity or role bundle; it performs an approved task with that task's scopes, for the
   task's duration, with human approval where the task classification requires it.
3. **Temporary scope extends to tasks.** Authority can exist only because a task is
   underway (migration validation, audit prep); when the task ends, the authority ends.
4. **Teaching order** (site, decks, first Wesco minutes): map before governance —
   org chart maps reporting; duty graph maps how work and responsibility actually move;
   authority follows the task; agents are the why-now, introduced last.
5. **Naming**: Duty Graph is the product and the visual operating model; the Duty Ledger
   is subordinated to "the structured record underneath it" in outward-facing material.

This does not change the pilot posture (ADR-0013) and aligns with Ryan's ask — the §8 demo
is precisely task/scope-level: show the bot's rules, catch the SoD conflict at creation.

## Refinement 2 (2026-08-30): the performer, and mapping vs enforcement

Second external critique pass (of the rebuilt site). Two corrections now canonical:

**Authority does not literally attach to the task — the task *defines* it; the performer
*receives* it.** A CISO can correctly object that permissions belong to identities,
workloads, sessions and service principals, never to tasks. The precise statement: *the
task defines the authority required; that authority is granted only to the approved human
or agent performing it.* This inserts a first-class **Performer** object between Task and
Scope, and it resolves the cross-department question cleanly: duty ownership never implies
task authority. Procurement can own "Onboard supplier" while the bank-verification task is
performed by a Finance analyst (hand-off pattern) or by an approved agent under a
temporary task scope (cross-boundary pattern) — in neither case does the Procurement owner
receive bank access. Bridge sentence adopted for outward material: *"Departments own
systems. Duties cross departments. Tasks are the bridge."*

**The Duty Graph maps and justifies authority; IAM/PAM/IGA systems enforce it.** Never
imply the product provisions or revokes. "Task completes → authority ends" becomes "task
completes → the *justification* for that authority ends"; identity systems use the map to
provision, review and retire. This is the wedge stated safely: we are not replacing
Okta/SailPoint/Saviynt — we supply the attribute they never had (*why should this
authority exist?*). Corollaries, all applied to the site:
- Identity is complementary, not replaced: IDENTITY (who) + DUTY (why responsible) +
  TASK (what now) = JUSTIFIED AUTHORITY.
- AI is a **performer**, not a fourth layer — a human and an agent are both possible
  performers of the same task, under the same limit.
- Duties attach to **positions/roles**, held by the people currently responsible (the
  graph survives turnover).
- Audit inputs stated honestly: roster + system inventory + **read-only access exports**
  (the no-task-behind-it finding requires entitlement data; still nothing installs).
- "Exact authority" → "minimum authority, **validated** by work and system owners" —
  AI proposes, humans attest (Pedigree-native).
- Provenance shown on scope cards: duty owner ✓ task performer ✓ system owner ✓.
- Business language leads, machine-readable underneath ("Onboard Supplier" over
  SUPPLIER.ONBOARD).

**Locked object model** (definitions to hold across site, decks, schema work):
Position (a seat) · Person (the human currently in it) · Duty (outcome accountable for) ·
Task (unit of work fulfilling it) · Performer (approved human or agent executing it) ·
System (where) · Scope (minimum capability there) · Approval (required human decision) ·
Evidence (proof it happened) · Lifecycle (begins / recertifies / ends).
Governing principle: *one accountable duty owner; many tasks; each task has an approved
performer and only the authority required to perform it.*
