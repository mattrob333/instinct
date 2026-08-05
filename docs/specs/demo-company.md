# Spec — Demo Company: Driftline Coffee Roasters

The golden-path narrative for the Phase-1 prototype. Resolves map ticket #13; the seed dataset
(#15) implements this file. Every prototype screen tells this one story.

**Driftline is fictional, by design.** Matt's brief was "pick an up-and-coming 5–10 person
startup"; a *real* named company was deliberately rejected: attaching invented financials,
weaknesses, and org gaps to a real business fabricates facts about a real company — the exact
opposite of Instinct's provenance pitch, and unusable in front of clients. Driftline is modeled
on the real archetype instead. (The prototype plan already required "one coherent fictional
company.")

**Why this archetype demos well:** a coffee roaster's value chain is physical and instantly
legible on a screen share (source → roast → pack → sell); an 8-person org is small enough to read
in one chart yet real enough to have an unowned responsibility; the constraint is a flow problem
anyone recognizes; and the size band makes the calibrated-BIC story vivid — nobody would tell an
8-person roaster to become Blue Bottle, which is precisely the point of "next rung vs. north star."

## Identity

- **Driftline Coffee Roasters** — specialty roaster, direct-to-consumer subscriptions + café
  wholesale. Founded 4 years ago. ~$1.8M revenue. 8 people.
- **Revenue mix:** subscriptions 38% (410 active), wholesale ~45% (26 café accounts), events and
  one-off retail ~17%.
- **Stack (for Systems + the export scene):** Shopify (DTC + subs), QuickBooks, Slack
  (all-company), Google Workspace, a shared spreadsheet for wholesale pricing, roaster production
  log on paper. **Runtime target for the agent export scene: Slack** — an 8-person startup lives
  there, and it makes the "we meet you on your stack" beat concrete.

## Org (roster received pre-call)

| Person | Role | Note |
|---|---|---|
| Maya T. | Founder/CEO | Approves all spend; roasts every wholesale sample personally |
| Jonah K. | Head Roaster | Production, sourcing; 3 responsibilities |
| Priya S. | Ops & Fulfillment | Pack/ship, inventory; 5 responsibilities |
| Deb | Assistant Roaster | Reports to Jonah |
| Rae | Marketing | Reports to Maya |
| Sam | Customer Experience | Reports to Priya |
| ×2 | Packers | Report to Priya |

**The org gap the audit surfaces:** *Wholesale* has no owner — leads, samples, quotes, and
reorders all route through Maya informally. This is the amber flag on the org chart, and it
books the follow-up meeting in the demo.

## The constraint narrative

- **Symptom:** wholesale growth has flatlined at ~26 accounts despite steady inbound café leads.
- **Mechanism (surfaced across the screens):** sample-to-quote averages **9.2 days** — Maya
  roasts every sample batch herself between production runs, quotes are one-off emails with no
  standing price sheet, and existing accounts reorder by texting Maya directly.
- **The agreed constraint:** *wholesale throughput is capped by sample-to-quote lag, with the
  founder as the key person.* Throughput measure: **sample → first order, in days.
  Current 9.2d, target 48h.**
- **Canvas deltas that point there:** Revenue Streams scores 1 (ad hoc recurring — subs healthy,
  wholesale reorders in a text thread), Key Activities 1 (sample roasting undocumented,
  founder-bound), Channels 2, most other sections 2. The throughput links make the reveal
  computed, not asserted.
- **BIC calibration (Revenue Streams example):** next rung = top 20 accounts on standing weekly
  orders, one price sheet; north star = 50%+ recurring across subs + standing wholesale, churn
  <5%.

## The prescription (what the demo carries end-to-end)

1. **Process intervention (P1):** 48-hour sample workflow — samples pulled from Thursday
   production roasts, price sheet in the box. *Shows an intervention that is not an agent.*
2. **Governed agent (P2):** the **Wholesale Desk** agent, in Slack — drafts quotes from the
   standing price sheet, chases samples, nudges reorder-day accounts; owner: Maya; approvers:
   Maya; scopes: Shopify read, price-sheet read, Slack #wholesale write; prohibited: sending a
   quote without human approval, any discount beyond the sheet. *The manifest → trim → sign →
   export-to-Slack beat.*
3. **Org intervention (P3):** wholesale ownership assigned (Sam grows into it), standing-order
   conversions tracked in the weekly review.

**Weekly review beat:** three weeks later — lag down to 9.2 → 7.1 → 5.4d, two accounts converted
to standing orders, one price-sheet conflict caught by Memory, constraint re-confirmed.

## Rules for the seed dataset (#15)

- Deterministic: same walkthrough every run; timestamps relative to "demo day."
- Every fact carries source + confidence + lifecycle, per [company-model.md](company-model.md) —
  the research brief ships with a few deliberately wrong public claims (e.g. a stale "$14 flat
  shipping" page) so the reject-and-keep beat is demonstrable.
- All numbers in this file are illustrative fiction and live only in seed data — never presented
  as market fact ([ADR-0009](../adr/0009-adopt-waveforge-patterns.md), rule 5 applies to real
  clients, not to clearly-labeled demo fiction).
- Vertical note: the demo vertical does **not** commit the Phase-2 real-pilot vertical — that
  decision returns when the Phase-2 map is charted, per the disposition of old tickets #4/#7/#8.
