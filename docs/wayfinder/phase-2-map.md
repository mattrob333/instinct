# Map: Phase 2 — Backend v0, the wired slice

> Snapshot of [issue #23](https://github.com/mattrob333/instinct/issues/23) (`wayfinder:map`),
> charted 2026-08-06. The issue is the live map; this file is the in-repo record. Supersedes
> [Phase 1 (#12)](https://github.com/mattrob333/instinct/issues/12) — closed with disposition:
> destination reached via the v5.6 demo, built hands-on rather than through the ticket
> frontier; #16 (user-test protocol) carried forward.

## Destination

`advisor-os` runs the first wired end-to-end slice of the real product, built to the
architecture of record ([docs/07-backend.md](../07-backend.md) + the three backend specs).
Done when 07-backend §5's **"done means"** holds in production infrastructure: a real company
name goes in one end; a sourced brief, a transcript-tagged fact set, a real email, and a
Friday Slack post backed by a real Sheet come out the other — and in parallel, a fixture agent
request compiles, gets ruled, gets signed by a client key the advisor provably cannot use,
boots read-only, and leaves a chained refusal receipt when it steps out of bounds.

The clickable demo (v5.6) is the **acceptance spec for every surface**.

## Planning doctrine (binding)

- **Contracts frozen in excruciating detail up front** (#19); everything else planned
  just-in-time.
- **Slices planned to build-ready depth only when the previous slice lands**; one slice in
  flight at a time.
- **The walking skeleton deploys with CI before anything dances** (#21).
- **Coding agents build only against frozen contracts + golden fixtures** (#20), with
  file-exclusive assignments; work that no fixture can check doesn't get delegated.

## Children at charter

| # | Ticket | Type |
|---|---|---|
| [#18](https://github.com/mattrob333/instinct/issues/18) | Bootstrap `advisor-os`: layout, toolchain, CI, standards | grilling |
| [#19](https://github.com/mattrob333/instinct/issues/19) | Contract freeze v1: DDL, `assert()`, events, scope/ledger shapes, API | task |
| [#20](https://github.com/mattrob333/instinct/issues/20) | Golden fixture corpus (Driftline seed → executable spec) — blocked by #19 | task |
| [#21](https://github.com/mattrob333/instinct/issues/21) | Slice 1 — walking skeleton — blocked by #18, #19 | task |
| [#22](https://github.com/mattrob333/instinct/issues/22) | BIC Template Builder (Framework Run) — after the slice-6 harness | task |
| [#16](https://github.com/mattrob333/instinct/issues/16) | User-test protocol (carried from Phase 1) | grilling |

Build order thereafter (07-backend §5, slices 2–6 unticketed until their turn): compiler core
→ notary + live Research Brief → runtime v0 + simulated call → consequential actions + email →
value ledger + register + Framework Run harness.

> **2026-08-10 · ADR-0015 names the back half's surface.** The Pulse (workspace front door,
> demo v5.8 stop 06) is the customer-facing rendering of M4–M6: outbox→Inngest intake,
> classification + constraint re-check, routed/gated/attested work. Slice-4 planning should
> treat the demo's Pulse reel as its acceptance spec alongside 07-backend §5's done-means.
> The demo through v5.6 was this map's acceptance spec; v5.7–v5.8 extend it (rail groups +
> the Pulse) without changing the destination.

## Open decisions

- ~~Pilot posture~~ **Decided 2026-08-06: enterprise-first, Wesco-shaped**
  ([ADR-0013](../adr/0013-enterprise-first-pilot-posture.md)) — AP/SOX seed rule pack,
  fictional "Cobalt Industrial Supply Co." cast in all fixtures.
- v0 tenancy (full control-plane/worker split vs. single-tenant simplification until
  client #2).
- Supabase provisioning: a new project is $10/mo on Matt's org — Matt's call (new project vs.
  a schema inside an existing project vs. free tier via dashboard). Migrations validate
  against local Postgres meanwhile.

## Out of scope

Add-on content authoring; client-side MCP connections (Phase 3); Copilot/Teams adapters; live
Deepgram pass-1; Stripe; the roadmap's "what not to do yet" list.
