# ADR-0006: Company Brain splits into Company Model and Memory

**Status:** accepted (2026-08) · **Decider:** Matt

## Decision
The old "Company Brain" is two services and two product areas: **Company Model** (entities, facts,
relationships, decisions — what the business looks like) and **Memory** (sources, confidence,
conflicts, staleness, review queues — keeping it true).

## Context
One name was covering two jobs with different users: operators live in the model; whoever
maintains truth lives in the queues. The blueprint had already proposed the split and flagged the
UI question ("will users understand the difference?") for prototype testing.

## Consequences
- Two services with separable ownership; the fact-record standard (docs/specs/company-model.md)
  governs both.
- Whether they present as two nav areas or one area with queues is a Phase-1 prototype question.
