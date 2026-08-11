# 0016 — Frameworks: shown vs. run — classification vocabulary today, execution in Phase 4

Date: 2026-08-11 · Status: accepted

## Context

The Strategy Stack figure ([framework-dataflow.html](../explainers/framework-dataflow.html),
Fig. 01) draws **fifteen frameworks as executing programs** — each reading shared state,
computing, writing outputs back. The running product knows **eight framework ids**
(`balanced-scorecard, bmc, five-forces, jtbd, raci, theory-of-constraints, tows, value-chain` —
`FRAMEWORK_IDS` in `advisor-os` `backend/packages/runtime/src/classify.ts`) and does not *run*
any of them: the classifier only **tags** each incoming Pulse event with the framework
vocabulary it speaks (a supplier event speaks `five-forces`; a customer complaint speaks
`jtbd`). No BMC nine-box is maintained, no Five Forces analysis object is produced, no SWOT
quadrants are stored. Seven of the figure's fifteen nodes appear in the live vocabulary; the
eighth id, `value-chain`, isn't drawn in the figure at all.

The gap was caught from outside: an AI building the marketing site from the figure inferred
that the full stack runs, because the figure quietly implies it. Meanwhile the executed future
is already stubbed (`company_model_section` and `framework_variable` entity types in the
contracts' `primitives.ts`), the [roadmap](../06-roadmap.md) places framework contracts in
Phase 4, and Phase 2's deliberate limits say *"no generalized framework builder."*

## Decision

**Keep the sequence; fix the story.** Framework *execution* is not pulled forward. It remains
a Phase 4 slice — BMC first, as the shared state everything else reads: typed input/output
contracts, a runner that computes a framework's output from the company model and writes it
back through the `assert()` path with provenance, as `company_model_section` /
`framework_variable` entities, and a model view that renders the results. It does not jump
ahead of M5 (consequential actions through the gateway): the governance spine is the
differentiator; a framework engine without it is a reports generator.

Until then, **classification is the frameworks' only live footprint**, and every surface that
shows the Strategy Stack carries the shown-vs-run disclosure. The figure stays as drawn — it
is the target-state schematic and a legitimate vision artifact — but it must say so on its
face.

### Canonical wording

Long form, for the site and any essay-adjacent embed (adapt the frame, not the substance —
surfaces that draw a different node count substitute their own number):

> The full Strategy Stack shown here — every framework running as one program — is the system
> Instinct is built toward; this figure is its schematic. Today, eight of those frameworks are
> live as the Pulse's classification vocabulary: every incoming event is tagged with the
> framework it speaks (a supplier change speaks Five Forces; a customer complaint speaks Jobs
> To Be Done), so the model knows which lens each signal belongs to before any human looks at
> it. Framework *execution* — maintaining the canvas, scoring the forces, computing the gaps
> as living outputs — ships with the intervention engine (roadmap Phase 4).

Short form, for captions and tooltips:

> Schematic of the target system. Eight frameworks are live today as classification
> vocabulary; framework execution is roadmap Phase 4.

## Considered options

Building execution now for two or three frameworks (BMC first) was considered and rejected
**for sequencing, not merit**: it is a multi-week `advisor-os` slice, it would leapfrog M5,
and it contradicts the roadmap's own deliberate limit. The scoping sketched above *is* the
first Phase 4 slice when its turn comes; this ADR is superseded framework-by-framework as
shipped contracts land, not by another ADR.

## Consequences

- [CONTEXT.md](../../CONTEXT.md)'s **Framework** entry distinguishes the two senses
  (classification vocabulary today; executed workflow in Phase 4).
- The figure carries the short-form line in its footer;
  [explainers/README.md](../explainers/README.md) lists shown-vs-run first among the known
  deltas, so nobody embeds the figure without the disclosure.
- **The demo needs no change.** It already surfaces only the live vocabulary (the Pulse reel's
  classify verdicts), and as a clickable prototype it is target-state by design (ADR-0008).
- The Strategy Stack site (`Business-Workflows-Website`) should adopt the canonical wording
  wherever the framework graph appears; **this ADR is the citation** — the site infers nothing
  from the figure again.
- The demo's deferred Company Model lineage view ("which framework produced this fact",
  ADR-0015) stays deferred: until Phase 4 there is nothing true to render behind it.
