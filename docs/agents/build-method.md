# The build method

Settled by Matt, 2026-08-07. One sentence: **Wayfinder charts the phase; the Factory gates
each feature; the Standards govern the build.** Three layers, three altitudes — they nest,
they don't compete.

| Layer | Answers | Lives |
|---|---|---|
| **Wayfinder** | What do we build next; when is a phase done | GitHub issues on `mattrob333/instinct` — one open `wayfinder:map` at a time, snapshot in [docs/wayfinder/](../wayfinder/) |
| **Factory gates** | How one feature goes from idea to approved code | `docs/plans/<feature-slug>/` in [`advisor-os`](https://github.com/mattrob333/advisor-os), next to the code |
| **Standards** | How agents build it safely | [`advisor-os` → backend/STANDARDS.md](https://github.com/mattrob333/advisor-os/blob/dev/backend/STANDARDS.md): frozen contracts, golden fixtures, file-exclusive ownership |

## The gates (adapted from the Software Factory Playbook — Dex Horthy)

Sequential documents, each requiring Matt's explicit sign-off before the next begins.
`00-status.md` in the feature's plan folder tracks approvals and the slice checklist.

- **Gate 1 — Product** (`01-product.md`): problem from the end-user's seat, one measurable
  success metric, a 3–6 sentence announcement, and mockups. **No technical language** — this
  gate is written so a non-coder rules on it. Mockups follow the Instinct design system;
  the [clickable demo](../demo/README.md) stands as the approved Gate 1 for the product as a
  whole — new screens gate individually and may mock as demo layers or plain HTML.
- **Gate 2 — Architecture** (`02-architecture.md`): system fit, endpoints, data model deltas,
  end-to-end call flow, external dependencies. Must cite — never restate — the architecture
  of record ([07-backend](../07-backend.md) + specs). A conflict with the record escalates to
  an instinct ADR before the gate can pass.
- **Gate 3 — Program Design** (`03-program-design.md`): file structure with justification,
  type signatures and stubs (no bodies), the call stack, test assertions before tests, and
  high-risk decisions listed for challenge. Where the design touches wire shapes, this gate
  IS a contracts amendment (versioned, in CONTRACTS.md) — the compiler enforces what the doc
  promises.
- **Gate 4 — Vertical Slices** (`04-slices.md`): slice 1 is the tracer bullet (runnable
  end-to-end, mocks allowed); every later slice is one testable capability with proof of
  function at its boundary. One slice in flight at a time.

## The collapse rule (anti-ceremony)

**Backend slices on the already-approved architecture skip Gates 1–3** — they collapse into
"contract amendment (if any) + slice plan," because map #23 marks those decisions closed and
gates must never re-litigate them. Full gates are for **new product surfaces**: screens,
client-facing workflows, anything where product judgment is the decision. The gist's own
skip-clause also applies: trivial tweaks, explicit "quick and dirty," throwaway prototypes.

## Approval protocol (every gate)

1. Write the doc to disk. 2. Summarize the 5–10 decisions it makes. 3. Ask: *"Approve Gate N,
or what should change?"* 4. Revise until Matt confirms. 5. Mark APPROVED with date in
`00-status.md`. 6. Only then proceed.

## Standing rules (inherited, binding)

- **Compact at boundaries** — every gate/slice conclusion lands in docs; nothing important
  stays only in chat. (Already practiced as advisor-os `DEVLOG.md` + `TODO.md`; boxes check
  only when done *and verified*.)
- **Real tests only** — no test that passes against pre-change code, no weakened assertions;
  golden fixtures are the acceptance bar.
- **Reviewable diffs** — slices stay small; agents get file-exclusive assignments.
- **Escalation boundary** — feature-local decisions live in the plan folder; decisions that
  outlive the feature or shape the product become **instinct ADRs**. The system of record
  does not move.
- **Resume rule** — a fresh session reads the plan folder first and continues from the first
  unapproved gate or unchecked slice; for phase context it reads the open wayfinder map.

Source: [Software Factory Playbook gist](https://gist.github.com/Maciejdziuba/88890d7e0eeefa5a8738bbe9fd5e20b8),
adapted — the gates and protocol are kept; the per-feature altitude, the collapse rule, and
the ADR escalation boundary are the Instinct-specific fusion.
