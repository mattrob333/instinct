# ADR-0007: Prototype before infrastructure

**Status:** accepted (2026-08) · **Decider:** Matt

## Decision
The roadmap governs sequencing: a clickable, seed-data visual prototype validates the mental model
and user experience before backend infrastructure is built. Storage schemas, pipeline seams, and
service plumbing are decided when a phase needs them, not before.

## Context
Two plans briefly coexisted — a build-ready-spec effort (wayfinder map) and the phased roadmap.
Matt chose the roadmap. Building proof in layers reduces the real risk first: that the product
loop isn't understandable or valuable, not that a database is missing.

## Consequences
- Planning tickets that specify infrastructure ahead of phase go out of scope until their phase.
- The prototype plan (docs/specs/prototype-plan.md) is the active Phase-1 artifact.
