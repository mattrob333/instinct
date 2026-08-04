# System Catalog

> **Service:** Capability · **User sees:** Systems · **Repo:** MiniPedigree · **Status:** schemas spec'd (v0.1)
> Its own service, despite sharing a repo with the Organization service.
> See the [Component Register](README.md).

**Role in system:** the machine-side inventory — applications, integrations, APIs, MCP servers,
access scopes, and the human who owns each one. Where [Pedigree](pedigree.md) answers *who exists
and what they're responsible for*, the System Catalog answers *what the company runs and what it
can reach*.

## Why it's listed separately

It has always been a first-class thing — a stage in [01-system-map](../archive/01-system-map.md), a node
in the relational graph, its own **Capability service** and **Systems** product area in
[06-product-blueprint](../archive/06-product-blueprint.md) — but it had no page, because its detail was
written inside the Pedigree component page as "System Catalog v0.1".

That's a filing accident of the two being built in one repo, and it's worth undoing: the two
services answer different questions, are consumed by different things, and will very likely be
owned by different people. A repo may hold several services; it should not lend them its name.

## What it holds

Per [pedigree.md](pedigree.md), where the v0.1 detail currently lives:

- Scopes catalogued from the IdP app index, MCP manifests, OpenAPI docs, and interviews
- Data-class tags on what each system holds
- Drift detection via catalog diffs
- Agent manifest composition through the **task × holdings × capabilities** join — the catalog
  supplies *capabilities*, Pedigree supplies *tasks*, the Authority Baseline supplies *holdings*

## Why it's load-bearing

It's half of the answer to "what may this agent touch." An agent manifest without it can name a
task and an owner but not the actual scopes, which means [Signet](signet.md) has nothing concrete
to attest against. The governance story depends on this inventory being real and current.

## Open questions

- Does it split from the MiniPedigree repo, or stay co-located with a clear internal seam?
- How is it kept current — connected discovery, periodic re-scan, or interview refresh? Drift
  detection implies something is re-scanning, but nothing yet says what.
- Who owns this service?
