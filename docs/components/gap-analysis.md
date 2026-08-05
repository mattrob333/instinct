# Gap Analysis

> **Service:** Gap · **User sees:** Priorities · **Repo:** none yet · **Status:** not started — no owner
> Newly promoted to its own service. See the [Component Register](README.md).

**Role in system:** turns a populated company model into a ranked constraint and a prescribed
intervention. It is the hinge between knowing what the business looks like and knowing what to do
about it.

## Why it earns its own service

It was never owned. In [01-system-map](../archive/01-system-map.md) it appears as a node in the graph —
`BRAIN → GAP → Personasmith` — and in [08-visual-prototype-plan](../specs/prototype-plan.md)
as a screen. It had no repo, no page, and no entry in the product blueprint's service table, even
though everything downstream of it depends on it.

That matters more than an ordinary omission, because of where it sits in the
[offer ladder](../05-business.md): it is the seam between the **Operating Map** (the mapping
engagement you sell once) and the **Agent Program / Operating Retainer** (the durable business).
The prescription *is* the product being sold at the point of highest value. An unowned hinge
there is the single most consequential gap in the system.

Folding it into a neighbour was considered and rejected. Inside the Framework service it becomes
"just another workflow" and loses its status as the thing every engagement drives toward; inside
the Session service it only works when a live call produced it, which strands the mapping-tier
case where there is no call.

## What it consumes

- **Model** — the company's actual state, with provenance and confidence
- **Framework** — the best-in-class profile and, critically, the `throughput_link` for each
  section: the pre-encoded statement of *what a gap here implies about the constraint*
  ([02-call-module-spec](../specs/diagnostic.md), authoring rule)
- **Organization** — who owns the responsibility the gap sits under
- **Capability** — what systems and scopes already exist, so a prescription is buildable

## What it produces

- A per-section delta and a ranked list of gaps by throughput relevance
- A **constraint hypothesis** — agreed with the client, and their first decision record
- Prescribed interventions, of which a governed agent is only one type
  ([07-mental-model](../archive/07-mental-model.md): "Agents are one intervention type, not the product itself")

## The surface: Priorities is the constraint queue

Theory of constraints, as a page (Matt, 2026-08): the service keeps **every bottleneck it has
found**, ranked by throughput impact. Exactly one is **NOW** — the current constraint, the only
amber in the app, the only row Home shows. The rest wait their turn, each already carrying its
measure; retiring the current constraint **promotes the next** — already known, already measured,
no new diagnosis needed. Retired constraints stay on the page as history, which is the throughput
evidence the retainer renews on. This is why the weekly operating review always has an answer to
"what's next?"

**The page teaches the theory it runs on** (Matt, 2026-08): Priorities opens with the one-law
thesis ("a business moves at the speed of its narrowest point — relieve it, and the next one
surfaces") and an **interactive flow simulation**: the value chain drawn as capacity bars, the
binding constraint in amber, and a "relieve it" action that widens the bottleneck and animates
the amber to the next narrowest stage while the queue re-ranks beneath. Explicitly labeled
*simulation · illustrative* — the real queue re-ranks only from weekly-review data, never from a
button. The demo's version is the reference implementation.

## Open questions

- Is the constraint computed, advisory, or advisor-confirmed? The spec's close has the advisor and
  client agreeing it live on screen, which suggests computed-then-confirmed rather than automatic.
- Does one company have exactly one constraint at a time? Flagged as an open question in
  [06-product-blueprint](../archive/06-product-blueprint.md) and unresolved.
- How does a prescription stay live as the model changes — is it re-derived, or does it become a
  standing initiative that ages?
- Who owns this service, and which repo does it land in?
