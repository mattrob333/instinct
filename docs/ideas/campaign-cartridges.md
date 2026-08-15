# Campaign Cartridges — build the console once, sell the games

> **Status:** brainstorm, pre-ADR ([ideas/README](README.md)).
> **One line:** Instinct is a gaming system: one engine (model, memory, framework runtime,
> governance, Pulse), many cartridges (packaged waterfalls sold to different audiences on
> different marketing fronts).

## The split

**The console** — built once, never forked:

- Company Model + Memory (the save file and its truth maintenance)
- The framework runtime (Liveframeworks lineage: dependency graph, readiness, wakes,
  staleness — [ADR-0016](../adr/0016-engagement-seeds-the-framework-stack.md))
- Governance (Signet: manifests, notary, attestations)
- The Pulse (feeds → classification → constraint check → routed work)
- The Strategist (the one resident AI; the framework voices are its instruments)

**A cartridge** — cheap to author once the console exists. Formally:

```
campaign = {
  audience,            // who it's marketed to, on which front
  qualifying profile,  // what Stage-1 intake answers select it
  waterfall,           // the subset of the framework DAG it runs, in order
  victory condition,   // which constraint type it exists to relieve
  deliverables,        // the artifacts the buyer holds at the end
  vocabulary skin,     // what the surfaces are called for this audience
  price                // what it costs, against what it's worth
}
```

A cartridge is *content plus routing*, never code: it must read and write the one Company
Model. **The moment a cartridge needs its own store, it's not a cartridge — it's a fork,
and it's wrong** (shared premise #1, [ideas/README](README.md)).

## The catalog (first shelf)

| Cartridge | Audience / front | Waterfall core | Victory condition | Lineage |
|---|---|---|---|---|
| **The Diagnostic** (the original) | Advisors & their networks | Full engagement, stages 1–5 | Constraint named, agreed, prescribed | Built — the demo |
| **Acquirer Mode** (×4: Screen / Diligence / 100-Day / Exit) | ETA, search funds, micro-PE, then mid-market | See [acquirer-mode.md](acquirer-mode.md) | Thesis proven; multiple expanded | Deepest new idea |
| **GTM Sprint** | Founders post-product, pre-motion | Segments + JTBD + VPC + positioning workflows | Demand constraint relieved | Positioning Sprint (Super BMC) already exists |
| **Ad / Demand Engine** | Marketing leads, agencies | JTBD corpus + Kano + channel economics + watch feeds | CAC/payback inside target | Watering Holes add-on is the ancestor |
| **SOP / Ops Install** | Operators scaling past founder-mode | Value chain + org audit + 7S + RACI + agent bench | Delivery constraint relieved; processes survive the founder's absence | Org-audit stage + Agent Builder |
| **Offer OS** | Coaches/consultants/productized services | Hormozi Brain OS chain | Offer converts | Built (Super BMC workflow) |
| **Fundraise Prep** | Founders raising | BSC variables + moat story (VRIO) + Deal Room export | Round closed on the company's own evidence | Deal Room lens |
| **Exit Prep** | Owners 12–24 months out | Time-lapse + audit register + data room | Legibility priced into the multiple | Deal Room + Time-lapse lenses |
| **CEO's Daily Brief / Battle Plans** | Every workspace, as subscription | The Pulse, editorialized | The one thing to do today, every day | Easiest lift — a rendering, not an engine |
| **Team Install** (the org compiler) | Any diagnosed company; the natural Stage 6–7 productization | Org audit + System Catalog → chartered agent teams + routines deployed to the client's runtime, humans trained to run them | The department runs itself under human authority | **Executed once on ourselves 2026-08-15** — [org-compiler.md](org-compiler.md) |

## Qualification selects the cartridge

Stage-1 intake already captures engagement type; extend it to a short qualifying pass:
`company stage × business model × engagement goal → recommended campaign set`. This is the
choose-your-own-adventure done honestly — the system recommends the path to victory for
*this* business's stage, rather than lighting forty doors equally. The Conductor stays the
tiebreak: whatever campaign is bought, the constraint decides which framework gets the
floor next.

BIC templates were already per-vertical; this makes the waterfall per-vertical and
per-stage too. The qualifying question set is itself a compounding asset, same as the
templates.

## Multi-front marketing, one product

The same engine gets a landing page per front — advisor, acquirer, founder-GTM, operator —
each speaking its cartridge's vocabulary, each feeding the same waitlist spine (essay #2's
call). Liveframeworks stays the public playable demo behind all of them
([source-repos](../source-repos.md)).

**Guardrails, or this idea eats the brand:**

1. **One product name** ([register rule 1](../components/README.md)). Instinct is the
   console; cartridges are named *plays inside it* (…"run the GTM Sprint on Instinct"),
   never sibling brands. The moment a cartridge gets its own logo, naming architecture has
   failed again — that's the sprawl the register was built to kill.
2. **Cartridges ship from the register.** New cartridge ⇒ new catalog row here first
   (mirror of register rule 4). Audience, waterfall, victory condition, price — or it
   doesn't exist.
3. **Console before catalog.** A cartridge that requires engine work the roadmap hasn't
   reached goes in the catalog with status *blocked-on*, not into the build queue by side
   door. The roadmap's phase discipline ([06-roadmap](../06-roadmap.md)) survives contact
   with marketing.

## Why the console/cartridge cut is the right economics

- **Marginal cost of a cartridge → authoring, not engineering.** Each is a DAG subset +
  question set + skin + export template. The fifteen frameworks don't multiply; their
  *orderings* do.
- **Multiple fronts de-risk the wedge.** If the advisor motion is slow, the acquirer
  motion sells the same build; the daily brief monetizes idle workspaces. No front
  requires betting the engine.
- **Games sell consoles.** A buyer enters through one cartridge (the Screen, the GTM
  Sprint) and is standing inside the full workspace when it ends — every cartridge's last
  screen is the ignition cascade waking the rest of the stack. The cross-sell is the
  product working as designed, not a sales motion.
- **The catalog is the moat's index.** Engines get copied; a catalog of proven,
  evidence-backed campaign chains with BIC data behind them does not.

## Open questions

1. How does a cartridge's waterfall formally reference the DAG — named subset in canon
   (`campaigns.js` beside `frameworks.js`?) or config in the backend's pipelines spec?
2. Pricing architecture: per-cartridge one-shot vs. cartridges as retainer tiers vs. a
   subscription that unlocks the shelf. (Acquirer mode's sketch: wedge-SaaS → per-event →
   retainer.)
3. Which two cartridges launch the multi-front test? (Working hunch: Acquirer Screen +
   CEO's Daily Brief — one acquisition front, one retention engine.)
