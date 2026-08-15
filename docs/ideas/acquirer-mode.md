# Acquirer Mode — buy the map, move the constraint, sell the proof

> **Status:** brainstorm, pre-ADR ([ideas/README](README.md)). Matt's pick of the batch.
> **One line:** the advisor improves businesses for fees; the acquirer improves them for
> equity; Instinct is the same loop either way.

## Why this is not a pivot

The product is already shaped like a PE firm — [ADR-0015](../adr/0015-dashboard-ia-engagement-vs-workspace.md)
read through an investor's eyes:

| Instinct surface | Acquirer reading |
|---|---|
| The practice (Home: portfolio, stage, constraint, what's-waiting) | The fund view |
| The engagement (per-prospect funnel, runs once, ends in a paid diagnostic) | The deal (screen → diligence → close) |
| The workspace (per-client place the retainer buys) | Portfolio operations |
| Constraint reveal → decision record | The investment thesis, underwritten and recorded |
| Weekly Operating Review | The ops cadence / monthly portfolio review |
| Agent Audit Register | LP reporting, buyer diligence, continuation-fund evidence |
| The client brief / deal room export | The IC memo, and later the sell-side data room |

An advisor and an operating partner are the same user. The acquirer differs in three ways:
equity in the answer, a check on both ends of the loop, and repetition (twenty deals, not
one client). All three make the product *more* valuable, none change its architecture.

## The deal lifecycle as four waterfalls

Each is a campaign in the [cartridge](campaign-cartridges.md) sense: a scoped framework
waterfall + a vocabulary skin + a victory condition.

### 1 · The Screen (pre-LOI, public data only, batch)

Liveframeworks' original trick — URL + one paragraph, no target cooperation — pointed at
deal flow. Run the cheap terrain waterfall (draft BMC, Industry Map, Five Forces, PESTLE)
across the whole pipeline of targets and rank by **constraint tractability**: buy the
business whose constraint you know how to move. A distributor choked on logistics you have
a playbook for beats a healthier company whose constraint you can't touch.

- Every other screen ranks targets by financials; this ranks by *fixability, per acquirer*
  — the fund's playbook library (below) is literally the ranking function.
- The `lifecycle: unverified` + confidence discipline is exactly what a pre-LOI read
  honestly is. Nothing pretends to be fact before management meetings.
- **New build:** batch execution over N companies + a ranked screen view. The per-company
  pipeline exists (Research service).

### 2 · The Diligence waterfall (post-LOI)

The engagement, run with stakes:

- Guided session → management meetings. Org audit → key-person-risk map. BIC deltas → the
  value-creation inventory. Rejected seller claims are kept — a claim that failed
  verification is diligence gold.
- The constraint reveal becomes the **thesis, recorded as a decision record**: *we believe
  the constraint is X, we can relieve it with Y, relief is worth Z of EBITDA.*
  Underwriting you can hold yourself to.
- Audit Register entry #001 = the deal's provenance: who claimed what, when, on what
  evidence. QoE firms do the financial version; nobody systematizes the operational version.
- **New build:** a thesis field on the constraint decision record; IC-memo rendering of
  the engagement report. Both are skins.

### 3 · The 100-Day waterfall (post-close)

The ignition cascade ([ADR-0016](../adr/0016-engagement-seeds-the-framework-stack.md)),
compressed and sequenced by the thesis. Day one the model already exists — diligence built
it; no second discovery.

- The Conductor's job is explicit: **prove or falsify the thesis fast.** Constraint where
  underwritten → the prescription fires; [Standing Orders](lenses-over-the-pool.md#3--standing-orders)
  make the 100-day plan execute itself inside notary-signed boundaries.
- Constraint *not* where underwritten → the model says so in week three, not month nine.
  "We were wrong about why we bought this," early, is worth more than any dashboard PE
  currently owns — and it is politically survivable only because it's computed from
  evidence, not asserted by a junior partner.
- **New build:** none beyond ADR-0016's ignition + standing orders.

### 4 · The Exit waterfall

The Deal Room lens, matured for its real buyer. Thesis in one line: **legibility is
multiple expansion.** Of two identical businesses, the one that comes with a typed,
sourced, attested operating model — three years of fact records, the constraint's
documented journey, governed agents with audit registers, a self-assembling data room — is
cheaper to diligence, safer to integrate, and demonstrably run by a system rather than a
founder's head. It prices accordingly.

- The Time-lapse lens renders the equity story: entry model vs. exit model, throughput
  series attached. The renewal deck and the exit deck are the same artifact at different
  dates.
- **New build:** data-room export = `export_workspace()` + the Audit Register generator,
  re-templated.

## Homogenization — instruments, not processes

Homogenizing *processes* across a portfolio is how roll-ups destroy value: you flatten
what made each acquisition worth buying. Homogenize the **instruments** instead — which is
what the architecture already does:

1. **One schema, N businesses.** Every portco decomposes into the same typed variables.
   Never force the HVAC roll-up's intake onto the software company — but query churn
   drivers, supplier concentration, or constraint type across the portfolio in one pass.
2. **The playbook library compounds.** A pricing play or SOP campaign that demonstrably
   moved a constraint in one portco is captured as a framework chain with evidence and
   *installed* in the sister company that shares the constraint type. Best-practice
   propagation as a deployable artifact, not a quarterly ops call.
3. **The agent bench travels.** The same governed manifests (collections, quote desk,
   review response…) install into every acquisition, re-scoped per company, each with its
   own client-side notary per [ADR-0011](../adr/0011-notary-authority-is-client-side.md).
   The fund's operational IP as portable signed software instead of tribal knowledge in
   three partners' heads.
4. **Cross-portfolio synthesis** = the variable pool at fund scale: three portcos buying
   from the same supplier → negotiate as one; overlapping System Catalogs → consolidation
   no CFO had visibility to find.
5. **The private BIC flywheel:** after ten deals in a vertical, the fund's best-in-class
   templates are drawn from businesses it actually operated — proprietary diligence
   intelligence no data vendor sells.

## Who buys first

**Not Blackstone. The search-fund / ETA / micro-PE crowd** — thousands of people buying
$1–10M SMBs off the silver tsunami. They are one person acquiring a business they've never
operated: no diligence team, no operating partners, a seller whose company lives in their
head. For them this is not tooling — it's **the operating partner they can't afford.**

- Same buyer profile as the advisor network: individual, moves fast, closes on a demo.
  Same sales motion, not a new one.
- Holdco Twitter / the ETA community evangelizes tools unprompted; the Screen is a
  shareable artifact machine ("I ranked 40 targets by constraint tractability" is a post
  that sells itself).
- Mid-market PE is the up-market pull *after* case studies exist; enterprise posture
  ([ADR-0013](../adr/0013-enterprise-first-pilot-posture.md)) is unaffected — Wesco-style
  design partners and acquirer mode are different fronts of the same engine.

## Pricing sketch

Advisors pay retainers; **PE pays out of carry.** Price against the value of the flip:

- The Screen: per-seat SaaS (deal-flow tool money, low friction, the wedge).
- Diligence waterfall: per-deal fee (diligence-line-item money — QoE reports run $25–75k;
  the operational twin can price alongside).
- Workspace: per-portco retainer (the existing retainer, renamed).
- Exit waterfall: per-event fee or success-linked (data-room + register export).
- Fund license bundles all four when a firm standardizes on it.

## What this does NOT change

- No new services. Every stage above is Research / Session / Gap / Framework / Governance /
  Pulse wearing deal vocabulary.
- One product name (register rule 1). "Acquirer mode" is a campaign catalog entry, not a
  second brand.
- The fictional-company rule holds in all demo material — invent a fund and a target
  (Driftline gets acquired?) before showing this to anyone.

## Open questions (the ADR that graduates this decides them)

1. **Walls between portcos.** Cross-portfolio synthesis requires reading across
   workspaces. Default must be walled; aggregation is fund-level and opt-in. Where does
   the aggregate live — a fund workspace as a first-class thing?
2. **Whose model is it at exit?** If the workspace transfers with the sale, the data room
   is the product; if the fund keeps the history, the buyer gets an export. Contractual
   default needed before the first real deal.
3. **Thesis falsification politics.** The system will sometimes prove the fund wrong
   mid-hold. That's a feature for operators and a liability memo for LPs — how the record
   is scoped (internal decision record vs. LP-visible) needs a deliberate call.
4. **Sequencing.** Acquirer mode before or after the advisor beta hardens? Same engine
   argues "after"; identical sales motion argues "in parallel on a landing page + the
   Screen only."
