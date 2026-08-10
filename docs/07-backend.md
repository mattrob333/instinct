# 07 — Backend

The backend architecture of record: how the systems, agents, harnesses, APIs, MCP servers,
workflows, and skills behind the demo actually get wired. This is the synthesis of three
parallel deep-design passes run 2026-08-05; the full designs are the three backend specs —
[data model & events](specs/backend-data-model.md), [agent harness & governance
runtime](specs/backend-agent-runtime.md), [pipelines & integrations](specs/backend-pipelines.md).
Where a spec and this doc disagree, this doc wins (normalizations in §6).

**Code lands in [`advisor-os`](https://github.com/mattrob333/advisor-os)** (branch `dev`;
[ADR-0008](adr/0008-instinct-repo-is-docs-only.md)) — this repo
carries the design. The clickable demo remains the reference rendering for every surface named
here.

## 1 · The shape: three planes, one ledger

```
             ┌─────────────────────────────────────────────────────┐
             │                COMPANY MODEL (Postgres)             │
             │  one write path: assert(subject, patch, provenance) │
             └────────────┬───────────────────────┬────────────────┘
   pipelines write ▲      │ reads                 │ reads
                   │      ▼                       ▼
  ┌────────────────┴──┐  ┌───────────────┐  ┌───────────────┐  ┌──────────────────┐
  │  INTAKE PIPELINES │  │ COMPILE PLANE │→ │ NOTARY PLANE  │→ │  RUNTIME PLANE   │
  │ research · session│  │ request →     │  │ per-scope     │  │ Agent SDK worker │
  │ review · refresh  │  │ manifest      │  │ ruling → sign │  │ + MCP gateway PEP│
  └───────────────────┘  └───────────────┘  └───────────────┘  └──────────────────┘
                   │              │                 │                    │
                   ▼              ▼                 ▼                    ▼
             ┌─────────────────────────────────────────────────────────────┐
             │   EVIDENCE LEDGER — append-only, hash-chained per workspace │
             │   Audit Register and Weekly Value Report are read-only views│
             └─────────────────────────────────────────────────────────────┘
```

- **Intake pipelines** (research, live session, weekly review, refresh) fill the Company Model.
- **Compile plane** turns a plain-language agent request into a manifest proposal — LLM only for
  intent resolution over a *closed* candidate set and for cited prose; every scope is a pure
  deterministic join (`trim(proposed, ceiling, rulepack)`), re-derivable bit-for-bit from a
  pinned `CompileRecord`.
- **Notary plane** is client-side authority (ADR-0011): per-scope keep/narrow/deny rulings,
  signature over a canonical binding-set hash, key custody in the *client's* KMS with a key
  policy that excludes the advisor — enforced by infrastructure, not application code.
- **Runtime plane** boots nothing unsigned: attestation verified at boot, system prompt
  assembled deterministically with citations inlined, MCP allowlist installed, credentials
  leased ≤24h and tied to attestation state, kill switch one action away.
- **The ledger** receives every compile, ruling, signature, boot, refusal, gate, stale mark,
  task outcome, and revocation. The Agent Audit Register (ADR-0010) and the weekly value
  report (ADR-0012) are both *generated* from it — never assembled by hand.

## 2 · Storage: one Postgres, one write path

One **Supabase Postgres** database, schemas `core` + `ledger` + `audit` — *not*
schema-per-service; the product's central join (`task × holdings × capabilities`) crosses four
services and the register spans them all. Multi-tenancy is `workspace_id` on every row + RLS
(JWT claims: workspace + role ∈ operator/notary/advisor). Two structural rules live in the
database itself: the advisor role cannot insert attestations (ADR-0011 as an RLS policy plus a
signer-grant check constraint), and **no write reaches the model except through
`assert(subject, patch, provenance)`** — no provenance, the function raises. Provenance is two
tables (`source_ref` + append-only `assertion`); every entity is a rebuildable projection with
a `content_hash = sha256(JCS)` (RFC 8785, stable across languages).

The `citation` table (`from, to, to_hash`) does double duty: it is the provenance edge for
every compiled manifest line *and* the staleness dependency graph — a hash change walks the
graph upward via recursive CTE and re-queues every dependent attestation for human re-approval
(ADR-0009: nothing is silently re-blessed). Weekly-review publish is **one transaction** with a
`changeset_id` and a single batched staleness cascade.

`export_workspace()` ships a signed, offline-verifiable bundle (entities + full assertion log +
ledger with verifier + manifests) — anti-lock-in as a product feature, built before the first
paying client.

## 3 · Workflows and pipelines

**Engine: Inngest** (durable functions, TypeScript). Steps are the retry/memo unit; Inngest
consumes the ledger's transactional-outbox events (`model.revision.published`,
`attestation.staled`, `constraint.promoted`, …) — consumers never poll.

| Pipeline | Trigger | Contract highlights |
|---|---|---|
| `research.run` | `intake.submitted` | 7 durable steps; raw sources written before any LLM sees them; per-source extraction; question **lineage** required; bottleneck candidates need ≥2 independent signals — **no signal ⇒ no candidate**; $2.50/run hard cap → partial brief with honest gaps |
| Live session capture | advisor opens session | Deepgram streaming passes 1–2 (draft card ≤6s, hard drop 10s), Fireflies webhook pass 3; proposals only — advisor ✓ promotes, ✕ writes a kept `rejected` fact |
| Maintenance & refresh | review webhook · refresh buttons · nightly TTL | Content-hash diffing (refresh <$0.40); deltas always enter `unverified`; conflicts opened, never auto-resolved |
| Delivery | `diagnostic.completed` · Cal.com webhook · Friday cron | One React Email renderer → email + Markdown + HTML export; weekly value report posts to the shared Slack channel with Block Kit baseline prompts — the reply permalink *is* the provenance |
| Framework Runs | on demand | One harness for Watering Holes / Content OS / Positioning Sprint: preconditions gate (refuses a thin model honestly), typed variables in/out, outputs land `unverified` |

**Model tiers** (per the current API): `claude-haiku-4-5` for extraction volume,
`claude-sonnet-5` for briefs/questions/synthesis, `claude-opus-5` only for the constraint
narrative. Issued agents pin `provider + model_id` in the manifest binding hash — a model change
is a version bump that re-queues approval; provider deprecation raises a staleness event, never
a silent substitution.

## 4 · Agents, harness, and MCP

- **Execution kernel: the Claude Agent SDK**, run tenant-resident (worker + gateway in the
  client's cloud; only the control plane shared). Its pre-tool permission callback is our
  policy-enforcement point — the honest framing is PDP everywhere / PEP within our runtime,
  with platform-native scopes (L2) and signed residual risk (L3) covering the rest.
- **A scope is `(system, resource_selector, action_class, field_set)`**; the System Catalog maps
  systems to MCP servers and tools; compilation emits per-scope allowlist entries with argument
  predicates (one spreadsheet ID, one channel, a column mask). All MCP traffic transits the
  Instinct MCP Gateway.
- **Credentials**: one identity per agent, secrets in the client's secret manager, broker-issued
  leases ≤24h and never beyond attestation expiry — revocation propagates within the lease
  window by construction.
- **Approval gates** on consequential action classes: WebAuthn decision over the gate's content
  hash (deliberately *not* the notary key — issuance and per-action approval are different
  authorities), deny on timeout. **Sequence-level SoD** rules evaluate over the ledger stream;
  agents inherit their owning human's SoD identity.
- **Runtime adapters** implement a five-method port (`deliver / ask / request_approval /
  present / resolve_identity`); Slack first, Copilot/Teams reuse the port (ADR-0003).
  Platform-specific bindings are a signed addendum attestation, keeping the manifest core
  portable.
- **Integration rule**: first-party integrations are REST + webhook in v0 (Slack, Fireflies,
  Deepgram, Sheets, Resend, Cal.com, Firecrawl/Exa/Places; Drive/Stripe/Gmail/Calendar in v1).
  **MCP is reserved for what issued agents touch at runtime** — where scopes and attestations
  apply. Mixing the two collapses the governance boundary ADR-0011 drew.

## 5 · Build order

Two interleaved tracks — the governance spine (M1–M6, runtime spec §7) and the diagnostic
slice (pipelines spec §7). The spine starts at the ledger because nothing upstream is worth
building until signatures verify; the slice starts at `assert()` because nothing is worth
ingesting until a fact cannot be written without a source.

| Step | Governance spine | Diagnostic slice |
|---|---|---|
| 1 | **M1** Ledger + signing spine: hash chain, WORM checkpoints, client-KMS + WebAuthn, standalone verifier + tamper demo | Schema + `assert()` on Supabase; RLS |
| 2 | **M2** Compiler core: `trim`, CompileRecord, re-derivation CLI, golden fixtures incl. privileged-creator | Inngest + Firecrawl-only `research.run` |
| 3 | **M3** Notary service: rulings, binding-set signature, staleness engine, degrade/suspend | Full gather + question lineage + candidate thresholds → **live Research Brief** (honest test: thin company ⇒ zero candidates) |
| 4 | **M4** Runtime v0 read-only: SDK worker, boot verification, MCP gateway, Slack adapter, credential broker, kill switch, refusal receipts | Simulated call (canned transcript, passes 2–3), advisor confirm/reject |
| 5 | **M5** Consequential actions: approval gates, sequence SoD on the AP/SOX seed, draft-only Gmail | Captured-model email + export (one renderer, three outputs) |
| 6 | **M6** Value ledger + generated Audit Register | Slack shared channel + weekly agent; Sheets value ledger mirrored to facts; Framework Run harness + Watering Holes Map |

**Done means:** a real company name goes in one end; a sourced brief, a transcript-tagged fact
set, a real email, and a Friday Slack post backed by a real Sheet come out the other — and in
parallel, a fixture agent request compiles, gets ruled, gets signed by a client key the advisor
provably cannot use, boots read-only, and leaves a chained refusal receipt when it steps out of
bounds.

**The Pulse rides this table's back half ([ADR-0015](adr/0015-dashboard-ia-engagement-vs-workspace.md)).**
The workspace front door demoed in v5.8 is the customer-facing surface of machinery this
build order already sequences: the outbox events Inngest consumes (§3 — `model.revision.published`,
`constraint.promoted`, `attestation.staled`, …) are its intake column; pipeline classification
plus the constraint re-check are its reasoning column; M4's routed work, M5's approval gates,
and M6's attestation/value rows are its work queue. It becomes visible read-only at **M4**,
gains its gates at **M5**, and completes (attested tickets → Audit Register rows, value
ledger) at **M6**. The demo's deterministic reel is its acceptance spec — including the
constraint-move re-sequence.

## 6 · Normalizations (cross-spec rulings)

The three passes converged almost completely; where they differ, these rulings are canonical:

1. **One write function, one name.** The pipelines spec's `recordFact()` and the data-model
   spec's `assert()` are the same function. Canonical name: **`assert()`** (the Postgres RPC);
   `recordFact` may survive as the TypeScript binding's local name, nothing more.
2. **Signing = client KMS + WebAuthn** (runtime spec §2). The data-model spec's
   browser-WebCrypto note is superseded — key custody in the client's KMS with an
   advisor-excluding key policy is the control that survives a security review.
3. **The outbox is the seam.** The data-model spec's transactional outbox +
   `LISTEN/NOTIFY` is the event source; Inngest (pipelines spec) is its consumer. One event
   architecture, not two.
4. **Model/provider lives on Deployment, not AgentManifest** (data-model spec §6.1) — and is
   *also* pinned inside the manifest binding hash at issuance (runtime spec §3). Both are true:
   the manifest pins what was approved; the Deployment records what is running.
5. **Baseline sources unify**: the runtime's `TaskOutcome.baseline_source ∈ client_confirmed |
   org_audit | needs_baseline` is the canonical enum; the pipelines' Slack Block Kit
   confirmation is the *mechanism* that moves a row from `needs_baseline` to
   `client_confirmed` (permalink = provenance).

## 7 · Standing invariants

Carved across all three specs; any implementation that violates one is wrong regardless of
what a spec says:

- The advisor never holds a signing key (KMS key policy, not code) — ADR-0011.
- No agent boots without a verified, current attestation; stale means degrade or suspend.
- No write without provenance; no number reaches a screen from a model; unmeasured renders as
  a gap or a floor, never an estimate — ADR-0009.
- Every refusal, gate, stale mark, revocation, and task outcome is a chained ledger event; the
  register and the value report are generated, never authored.
- Manifests stay runtime-agnostic (ADR-0003); platform detail lives in signed addenda.
- The workspace is exportable and offline-verifiable at all times.

## Open decisions for Matt

- **Wayfinder transition**: backend definition is Phase-2-shaped work; the one-map-per-phase
  rule (CLAUDE.md) says the [Phase 1 map (#12)](https://github.com/mattrob333/instinct/issues/12)
  closes with a disposition comment and a Phase 2 map opens. Matt's call on when.
- **`advisor-os` wiring**: implementation per §5 starts when that repo is attached to a session.
- **Pilot posture**: which client (Driftline-class SMB vs. the Wesco enterprise track's AP/SOX
  seed) drives M4's first real MCP server.
