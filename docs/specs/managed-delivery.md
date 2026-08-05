# Managed delivery — the adoption layer

**Decision:** [ADR-0012](../adr/0012-managed-role-delivery-model.md). **Source:** Corey
Ganim's playbook write-up of Phil Goodwin's managed-agent model (~21 agent setups converted to
recurring revenue; interview: [YouTube](https://www.youtube.com/watch?v=WY_DesGZhE4)). Adapted
to Instinct's stack and vocabulary — the playbook independently converges on our governance
thesis, which is why it bolts onto the end of the system so cleanly.

This sits **after** the journey the demo shows: diagnostic → constraint → prescription →
Agent Builder → issued agent. This spec covers what happens *then* — how the agent is
delivered, adopted, and proven, week after week. It is a large part of what the retainer buys.

## 1 · Sell a role, not an agent

The client hires a **digital employee** with one clearly defined role — not a tool, not a
login. In Instinct terms, the role already exists as structure:

| Playbook element | Instinct object |
|---|---|
| Job description | Agent Manifest (purpose, instructions, prohibitions) |
| Company knowledge & memory | Company Model + Corpus (provenance attached) |
| Tool access for the role | Scopes, each citing a holding or rule (compiler + notary) |
| Approval gates | Notary rulings + human approval on consequential actions |
| Monitoring & repairs | Evidence ledger, refusal receipts, weekly review |
| Workflow coaching | The shared channel + monthly workflow review |

First roles that work: admin/EA work, research & prospecting, recurring reports, file &
document management, content support. **One painful category first; deepen before adding a
second agent.**

## 2 · The light-bulb workflow

The first workflow is engineered, not hoped for: a real multi-step task the owner already
does and already hates (the playbook's example: find the email → find the invoice → make the
job folder → file the PDF → extract to a spreadsheet → return the link — done in minutes).
The goal is the owner's next question: *"what else can it do?"* — which is the roster's
pipeline. Driftline equivalent: the Sample Tracker chasing a stalled batch end to end.

## 3 · The shared channel

One channel with three members: **client + agent + operator** (Slack in our stack; the
Workroom when Collaboration ships; the playbook used Telegram — venue is interchangeable).
Why it works: the client watches how the operator talks to the agent (observable coaching);
the operator watches what the client asks (unclear instructions surface; new workflows get
spotted). The demo's `#agent-requests` and per-agent channels are this pattern.

**Shared source of truth rule:** important outputs land in human-readable, client-editable
artifacts — Sheets, workspace docs — never only in agent memory or chat scroll. (Plain-language
surface rule, ADR-0009.)

## 4 · The value ledger

Every completed task is logged: what was done, agent completion time, **estimated human time
returned**, and the hourly-value assumption — with the baseline either **client-confirmed** or
flagged **baseline needed** (the agent asks when it doesn't know). Weekly value report,
Friday cadence:

```text
WEEKLY VALUE REPORT — [Client] — Week of [Date]
TASKS COMPLETED · AGENT TIME · EST. HUMAN TIME RETURNED
HOURLY-VALUE ASSUMPTION ($X/hr — client confirmed Y/N)
BASELINES STILL NEEDED · ISSUES RESOLVED · NEXT WORKFLOW TO ADD
```

Never-invent-a-number applies in full: these are **ledger estimates, not audited savings** —
visible, correctable, agreed up front, reviewed at the Weekly Operating Review. The point is
to turn an invisible retainer into a visible operating record: most operators report what they
built; clients care about what the system *did*.

## 5 · Pricing matches proof

The playbook's progression, kept as principle rather than price list: infrastructure-only
setups ($500–$2k one-time) fail on adoption → transparent managed pilots (low monthly,
learning openly) → setup + retainer as fulfillment matures → target pricing only when value
is provable. Rules: never absorb infrastructure/model costs; charge for some of your time
from day one; tell early clients exactly why their price is lower (more attention, a hand in
shaping the service); raise only when proof and fulfillment improve. This slots into the
[offer ladder](../05-business.md) as the Agent Program → Operating Retainer mechanics.

## 6 · The paid-pilot sequence (adapted)

The playbook's 12 steps, compressed onto our funnel — the diagnostic already does the
opening work: (1) run agents on our own business first; (2) one deployment environment,
learned well; (3) first client from the existing network, transparent pilot pitch; (4) the
diagnostic finds the painful role (we don't guess — the constraint queue prescribes it);
(5) permissions + approval gates = Agent Builder activation (notary + corpus); (6) shared
channel from day one; (7) outputs to shared sources of truth; (8) value ledger from task one;
(9) baselines validated with the client; (10) first clear win → testimonial/referral;
(11) deepen the role before selling agent #2; (12) reprice on proof.

## 7 · Risk posture

The playbook's warning, which our governance layer answers structurally: an agent touching
email, financial files, or client data makes the operator responsible for permissions,
security, approval boundaries, monitoring, and recovery. In Instinct that responsibility is
not vibes — it's the manifest, the notary's signature, the receipts, and the register.
"Non-technical doesn't mean unaccountable" is ADR-0011 in one sentence.

## Demo tie-in

The Weekly Review page carries the **value-ledger card** (tasks, est. time returned,
client-confirmed rate, one baseline-needed row) as the reference rendering; the shared
channel and roster pipeline are already visible on the Agent Builder and Agent Roster stops.
