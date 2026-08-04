# Gap Analysis

> **Service:** Gap · **User sees:** Priorities · **Repo:** none yet · **Status:** not started — no owner
> Newly promoted to its own service. See the [Component Register](README.md).

**Role in system:** turns a populated company model into a ranked constraint and a prescribed
intervention. It is the hinge between knowing what the business looks like and knowing what to do
about it.

## Why it earns its own service

It was never owned. In [01-system-map](../01-system-map.md) it appears as a node in the graph —
`BRAIN → GAP → Personasmith` — and in [08-visual-prototype-plan](../08-visual-prototype-plan.md)
as a screen. It had no repo, no page, and no entry in the product blueprint's service table, even
though everything downstream of it depends on it.

That matters more than an ordinary omission, because of where it sits in
[04-business-model](../04-business-model.md): it is the seam between **Tier 2** (the mapping suite
you sell once) and **Tier 3** (the agent-harness retainer, which the business model names as the
durable business). The prescription *is* the product being sold at the point of highest value. An
unowned hinge there is the single most consequential gap in the system.

Folding it into a neighbour was considered and rejected. Inside the Framework service it becomes
"just another workflow" and loses its status as the thing every engagement drives toward; inside
the Session service it only works when a live call produced it, which strands the mapping-tier
case where there is no call.

## What it consumes

- **Model** — the company's actual state, with provenance and confidence
- **Framework** — the best-in-class profile and, critically, the `throughput_link` for each
  section: the pre-encoded statement of *what a gap here implies about the constraint*
  ([02-call-module-spec](../02-call-module-spec.md), authoring rule)
- **Organization** — who owns the responsibility the gap sits under
- **Capability** — what systems and scopes already exist, so a prescription is buildable

## What it produces

- A per-section delta and a ranked list of gaps by throughput relevance
- A **constraint hypothesis** — agreed with the client, and their first decision record
- Prescribed interventions, of which a governed agent is only one type
  ([07-mental-model](../07-mental-model.md): "Agents are one intervention type, not the product itself")

## Open questions

- Is the constraint computed, advisory, or advisor-confirmed? The spec's close has the advisor and
  client agreeing it live on screen, which suggests computed-then-confirmed rather than automatic.
- Does one company have exactly one constraint at a time? Flagged as an open question in
  [06-product-blueprint](../06-product-blueprint.md) and unresolved.
- How does a prescription stay live as the model changes — is it re-derived, or does it become a
  standing initiative that ages?
- Who owns this service, and which repo does it land in?
