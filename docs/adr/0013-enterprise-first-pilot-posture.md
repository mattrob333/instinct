# ADR-0013 — The pilot posture is enterprise-first (Wesco-shaped)

**Status:** accepted (Matt, 2026-08-06) · **Phase:** 2 ([map #23](https://github.com/mattrob333/instinct/issues/23))

## Decision

Phase 2's governance track is built to the **enterprise AP/SOX posture** first: the seed rule
pack, the compile and SoD fixtures, and slice 4's first real integration target are chosen for
a Wesco-class enterprise engagement (the design-partner track in
[docs/partners/wesco-design-partner-brief.md](../partners/wesco-design-partner-brief.md)),
not for a Driftline-class SMB.

## Consequences

- The first seeded rule pack is **SOX accounts-payable controls**: sequence-level separation
  of duties (vendor-create / bank-modify → approve-payment), dual control on bank-detail
  changes, payments human-only. These become the golden fixtures the compiler and runtime are
  tested against.
- Per the **fictional-company rule**, all fixtures and demo material use a fictional
  enterprise cast ("Cobalt Industrial Supply Co."); Wesco's name appears only in the partner
  brief — a test in the fixture suite enforces this.
- Driftline remains the diagnostic-track reference (research → brief → session), so the SMB
  path is not abandoned — the *governance* track simply hardens against the stricter customer
  first. Selling down-market from an enterprise-grade control story is easier than the
  reverse.
- Slice 4's first MCP/integration target is chosen for the AP/SOX demo (ERP-shaped read-only
  data source) rather than the coffee-roaster stack.

## Why

Wesco is the live design-partner conversation with the highest information value: their IAM
lead's requirements inventory (named ownership, creator-ceiling scoping, runtime SoD,
lifecycle staleness, 48-hour audit evidence) is precisely the product's differentiated
surface. Building the fixtures to their bar hardens the governance spine for everyone below
that bar.
