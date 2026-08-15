# Lenses Over the Pool — the variable soup, disciplined, and five products it yields

> **Status:** brainstorm, pre-ADR ([ideas/README](README.md)).
> **One line:** once the framework waterfall fills a single typed variable pool, every new
> "product" is just a lens over it — synthesis, war-gaming, benchmarking, standing orders,
> time-lapse, deal room, and a daily brief.

## The pool (Matt's "soup of units of data" — with the one discipline that keeps it soup)

This already exists in canon lineage: Super BMC's dual-output architecture — *"every
workflow emits a human artifact + schema-validated variables JSON; downstream workflows
read variables, not documents; a synthesis layer links variables and finds synergies"*
([super-bmc-atlas](../components/super-bmc-atlas.md)) — generalized to the whole sixteen-
framework stack ([ADR-0016](../adr/0016-engagement-seeds-the-framework-stack.md)).

The discipline: **every unit stays typed and carries provenance** (source, confidence,
freshness — the Fact Record). A soup where units are typed can be queried, joined, and
trusted; a soup where they aren't is a swamp. Memory is what separates the two.

### Synthesis: TOWS generalized to the whole board

SWOT→TOWS crosses four quadrants. The synthesis layer crosses *hundreds* of variables from
unrelated frameworks: the VRIO-surviving capability × the Kano delighter nobody built ×
the PESTLE regulation landing in Q2 = a product only this company can ship legally. Novel
strategy from unrelated parts is a combinatorial search over the typed pool; provenance is
what makes the client trust the weird ones. The Strategist runs the search; the Conductor
ranks what it finds against the constraint.

### The Roundtable rule (agents in the chat)

When frameworks are filled, their agents may join a full chat interface (the Buzz
Roundtable substrate — [buzz-roundtable](../components/buzz-roundtable.md)). One rule
keeps it magical instead of noisy: **an agent speaks only from its filled artifact, and
only when its variables are implicated.** The Moat Inspector interjects when someone
proposes growth on a capability that failed VRIO — with the evidence ref. Full context is
the admission ticket to the room; interruptions raise trust instead of burning it.

---

## The five lenses

### 1 · The War Room — assumption war-gaming

Every artifact carries assumptions and gaps. A simulator perturbs variables and replays
the affected waterfall: *churn doubles; the top supplier consolidates; the entrant
undercuts 30%.* Because the dependency graph is data, "replay what's affected" is the
staleness mechanic pointed at a hypothetical instead of a fact. Output: which strategies
are robust, which are load-bearing on one assumption — and the fragile assumptions become
next week's review questions. Strategy stress-tested before it's funded.
**Build seam:** staleness propagation + a hypothetical-fact overlay that never writes to
the real model. **Sells to:** every workspace; acquirer diligence especially.

### 2 · The BIC Flywheel — cross-client percentile intelligence

Every engagement fills the same typed variables; anonymized per vertical they become
distributions: "your CAC is 78th-percentile among specialty roasters; wholesale
concentration is 94th — that's the constraint clue." BIC templates stop being
hand-authored and start self-updating from real engagements. The compounding asset made
explicit — a moat that requires the advisor network's portfolio, which no single-client
tool can copy. (Fund-private version: [acquirer-mode](acquirer-mode.md).)
**Build seam:** aggregation service + consent/anonymization contract, template writeback.
**Caution:** consent architecture first; percentile claims must carry n and never
de-anonymize a peer.

### 3 · Standing Orders — strategy compiled to event handlers

The Pulse classifies events; standing orders answer them. The strategy compiles into
watch conditions with pre-approved plays: *competitor raises a round → refresh Five
Forces, run the counter-positioning play, brief the CEO. NPS drops two weeks running →
wake JTBD on recent churn calls.* Plays are notary-signed once, in advance — Signet
already solves the governance — so the system responds at machine speed inside
human-approved boundaries. Battle plans that execute themselves.
**Build seam:** condition grammar over Pulse events + play = campaign fragment + a signed
manifest per play. **Sells as:** the retainer's teeth; the 100-day plan's engine.

### 4 · The Time-lapse — the model diffed over time

Append-only fact records mean the model renders at any past date. Quarterly, play the
diff: the canvas a year ago vs. now; the constraint's journey (wholesale → roast capacity
→ demand); throughput at each stage. The renewal deck generates itself; the board update
is an export; emotionally it's the client watching their living system having lived.
Nobody cancels the thing that shows them their own history.
**Build seam:** point-in-time model queries + a diff renderer. Pure lens — zero new
capture. **Sells as:** retention, then the exit deck ([acquirer-mode](acquirer-mode.md)).

### 5 · The Deal Room — legibility, monetized at the exit

A company whose model is typed, sourced, and attested assembles a diligence-grade data
room in an afternoon: financial narrative from BSC variables, moat story from VRIO with
evidence, org and authority from the People map, the Agent Audit Register for the
AI-governance questions every acquirer now asks. Fundraise mode is the same artifact
pointed at investors. Years of retainer exhaust become the highest-stakes deliverable of
the company's life — and the advisor gets a seat at the exit table.
**Build seam:** `export_workspace()` + Audit Register generator, re-templated. **Sells
as:** per-event fee; the top rung of the offer ladder.

---

## The first easy lift: the CEO's Daily Brief

Named in the [cartridge catalog](campaign-cartridges.md) and called out here because it
should ship first: it is the Pulse editorialized — what moved, what it touched on the map,
whether it moved the constraint, the one thing to do today — rendered daily in the
field-manual voice ("battle plans"). A rendering, not an engine; the retainer's daily
heartbeat between weekly reviews; and the cheapest possible test of whether clients open
the living system unprompted.

## Order of operations (if all five graduate)

Time-lapse and Daily Brief first (pure lenses, zero capture risk) → Standing Orders (rides
Pulse + Signet as they harden) → War Room (needs the hypothetical overlay) → BIC Flywheel
last (needs portfolio scale + consent architecture) → Deal Room matures alongside
[acquirer-mode](acquirer-mode.md)'s exit waterfall.
