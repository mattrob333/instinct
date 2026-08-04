# ADR-0008: This repo is the docs-only system of record; code unifies in advisor-os

**Status:** accepted (2026-08) · **Decider:** Matt (direction), PM pass (mechanics)

## Decision
`instinct` holds design, decisions, specs, and the source-repo map — no application code.
Code from the historical repos is harvested into **advisor-os** (the app shell that becomes
Instinct), each harvest citing its source repo. We do not bulk-copy repos anywhere.

## Context
Matt asked whether to "Frankenstein" all repo code into one place. Bulk-copying six repos of
mixed-maturity code creates bloat and merge archaeology without making anything buildable. What
the unification actually needs is (a) one place that explains everything — this repo — and (b) one
codebase that receives working parts deliberately, with provenance — the shell.

## Consequences
- docs/source-repos.md is the harvest plan: per repo, what to take and where it lands.
- Historical repos are archived (read-only) once harvested, never deleted — they are the citations.
- If a harvested piece is reworked, the doc trail here is updated, not the source repo.
