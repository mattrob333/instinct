# ADR-0009: Adopt five Waveforge patterns; do not adopt the machine

**Status:** accepted (2026-08) · **Decider:** Matt

## Context

Waveforge is Matt's separate meta-builder project — a governed spec factory (idea → staffed
personas → critique waves → ruled objections → hash-bound approvals → PR), reviewed against
Instinct in Aug 2026. The products are different, but the governance DNA is the same, and five of
its mechanics are better-specified than our equivalents. See the pattern-source entry in
[source-repos.md](../source-repos.md).

## Decision

Adopt the following; each lands in the artifact named:

1. **Approval staleness invalidation → Governance service.** An approval binds to the exact
   content hash of what was approved; when anything upstream of it changes, dependent approvals
   are automatically marked **stale** and re-queue for human re-approval. For Instinct: a signed
   agent manifest binds to the hash of its scopes + the Authority Baseline entries it draws on;
   an org change or scope widening stales the attestation. Recorded as the spec-v0.3 candidate on
   [components/signet.md](../components/signet.md).

2. **Four-layer build specs from Phase 2 onward.** When a component moves from prototype to real
   build, its spec follows the product-forge method: Surface → Orchestration → Harness → Model,
   scoped top-down, built bottom-up — with a latency budget assigned to every AI call
   (instant / streamed / background / batch), jobs grouped into classes, a headless contract per
   class, model choices pinned per class with eval fixtures, and "prefer an existing harness over
   building one" as the default. A spec with unassigned latency budgets is not done.

3. **Plain-language surface rule.** No internals ever reach a client- or advisor-facing surface —
   no attempt numbers, exit codes, job ids, file paths, or stack traces, *including on failure*.
   Every system message is written from the user's side ("One agent's draft came back malformed —
   retrying," never "schema-invalid JSON"). Joins the design principles when the design language
   is codified into `docs/specs/design-language.md`.

4. **The listener contract for conversational AI.** Any Instinct AI that asks a human something
   (the session's next-question hint, the Strategist, the weekly review agent): one question per
   turn; **never answer the human's question on their behalf** — a guessed answer that looks
   correct is worse than a pause; a reply that asks for clarification is not an answer — re-ask.
   Cross-referenced from [specs/diagnostic.md](../specs/diagnostic.md).

5. **Never invent a number.** Every figure shown traces to a recorded measurement. An unmeasured
   value is labeled unmeasured — which is not zero — and any total containing an unmeasured row
   is presented as a floor. Applies to Home's throughput metrics, engagement economics, and every
   client-facing report.

## Not adopted, deliberately

Waveforge's wave machinery, seven-persona critic roster, and objection ledger are not brought
into this repo's workflow: wayfinder + ADRs already govern planning here, and a second planning
machine violates the one-path rule. Waveforge remains its own product; no code merges.

## Consequences

- Signet spec v0.3 work must include the staleness mechanic before agents are issued to real
  clients (Phase 5 of the roadmap: governed agent issuance).
- Phase-2+ build tickets reference this ADR for spec format; a build spec that skips latency
  budgets or eval fixtures gets bounced at review.
- Rules 3–5 are review criteria for every screen and every agent prompt, alongside the design
  principles.
