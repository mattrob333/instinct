# 05 — Business

How Instinct sells, who sells it, what compounds, and where it exits. Offer names per
[ADR-0004](adr/0004-retire-tier-language.md) — tiers are retired; things are named for what they are.

## Who sells, who buys

- **The channel is the advisor network.** Advisors — and critically, their salespeople — run the
  Diagnostic themselves after light training. Rev-share economics (the existing audit pipeline
  already shares roughly half of engagement revenue with the running advisor) mean the channel
  scales without our headcount. The product requirement that makes this possible is the
  salesperson-runnable constraint in [02-system-flow.md](02-system-flow.md).
- **The buyer** is an SMB/mid-market owner or executive. The diagnostic's benchmark ("here's what
  the best operators in your space do in this box") delivers value in the first call, before
  anything is sold beyond it.

## The offer ladder

| Offer | What it is | What the client leaves with |
|---|---|---|
| **Diagnostic** | The wedge: research brief, guided session (canvas + value chain + org + systems), constraint | The map of their business, the agreed constraint, the intervention plan, a seeded company model — **and the exported Company Model (Markdown), the tangible take-home**: agent-readable seed context for anything they build next |
| **Operating Map** | The full mapping engagement: person-by-person org audit, value chain, system catalog, authority baseline | A legible operating model with named owners — the prerequisite for governed agents |
| **Agent Program** | Prescribed agents delivered as **managed roles** ([ADR-0012](adr/0012-managed-role-delivery-model.md)): built, approved, deployed to the client's runtime, plus the adoption layer — shared channel, coaching, monitoring | Governed digital employees attacking the constraint, each with a manifest, an accountable human, and a **value ledger** proving what it did |
| **Operating Retainer** | Weekly operating review + the Strategist + Home metrics + model maintenance + the weekly value report | A model that stays true, and throughput evidence that it's working |

Each rung makes the next one the obvious purchase: the Diagnostic surfaces the constraint the
Operating Map scopes; the map produces the authority baseline the Agent Program requires; agents
running create the maintenance need the Retainer serves.

**Delivery mechanics** for the Agent Program and Retainer follow the managed-role playbook
([spec](specs/managed-delivery.md)): sell a role, not an agent; engineer the light-bulb
workflow first; coach in the shared channel; prove value weekly with client-confirmed
baselines; price to proof — transparent paid pilots at early-adopter pricing, raised only as
fulfillment gets repeatable and value gets provable. A working agent doesn't create adoption;
the adoption layer is much of what the retainer buys.

## Why the retainer is the durable business

One-shot diagnostics and builds are consulting revenue — good margin, no compounding. The retainer
is where the moat forms:

- The **model appreciates** — every review makes it more complete and current, and switching means
  abandoning it.
- The **weekly operating review** creates advisor-client cadence no tool vendor has.
- **Throughput evidence accumulates** — the before/after series is the sales asset for the next
  client in that vertical, and the renewal argument for this one.

## Path forward

1. **Prove** — run the Diagnostic end-to-end on real clients in one chosen vertical, with one
   complete BIC template. Bar: a trained non-founder can run it; the client agrees the constraint
   is real; at least one prescribed intervention gets bought.
2. **Productize** — harden the flow the proof exposed; author templates for the next verticals
   where real engagements are booked; ship the first runtime adapter the proof demanded.
3. **Scale the channel** — advisor onboarding kit, template certification, rev-share mechanics;
   the sales motion becomes: advisor's salesperson runs Diagnostic → constraint → ladder.
4. **Compound** — benchmark data, template library, manifest corpus (the assets in
   [04-market.md](04-market.md)) grow with every engagement.

Sequencing within builds follows the [Roadmap](06-roadmap.md) — prototype before infrastructure.

## Exit thesis

Build assets an acquirer can't easily assemble, and stay optionality-rich:

- **Identity/security acquirer** (the Entra/Okta/CyberArk orbit): the authority-baseline +
  attestation asset — cross-system human-to-agent authority mapping with audit evidence — is
  precisely what the agent-identity wave needs. This path was already scouted in the Pedigree
  work (design-partner track, "build to be acquired by an identity/security player").
- **Platform acquirer** (ServiceNow / Salesforce / HubSpot orbit): the operating-model layer plus
  SMB agent governance, with an advisor channel attached.
- **Consulting/PE rollup**: the productized diagnostic + template library as the modernization
  engine for a services portfolio.
- **IPO path** — honest framing: requires retainer ARR at SaaS scale and channel volume well
  beyond the proof stage. It's the long route; the asset-building above is identical either way,
  so we lose nothing by keeping it open. "Making waves" is a byproduct of the same choices:
  open, citable standards for manifests and attestations, and public benchmark insights per
  vertical, would put the category vocabulary in our hands.

## What we deliberately don't monetize yet

- Template marketplace / third-party template authoring — not until the format is proven across
  several verticals.
- Self-serve SaaS without an advisor — the advisor-run motion is the wedge; self-serve dilutes it
  before the brand exists.
- The Strategist as a standalone product — it's the retainer's engine, not a separate SKU, until
  the model it feeds on is proven.
