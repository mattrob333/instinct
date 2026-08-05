# Instinct Agent Harness & Governance Runtime — design

> **Design of record** — produced 2026-08-05 in the backend-definition pass (one of three
> parallel deep-design passes: data model, agent runtime, pipelines). The synthesis and the
> cross-cutting normalizations live in [docs/07-backend.md](../07-backend.md) — **where this
> doc and 07-backend disagree, 07-backend wins.** This doc's client-KMS + WebAuthn signing
> model is the canonical one. Product code lands in `advisor-os`
> ([ADR-0008](../adr/0008-instinct-repo-is-docs-only.md)).


## 0 · Shape

Three planes, one ledger.

**Compile plane** (stateless, deterministic-first) turns a request into a *manifest proposal*. **Notary plane** (client-side authority) turns a proposal into a *signed attestation*. **Runtime plane** (the harness) turns a signed attestation into a *running, enforced agent*. All three write to a single append-only, hash-chained **evidence ledger**; the Agent Audit Register and the value report are both read-only projections of it. Nothing crosses a plane boundary except by content hash.

---

## 1 · The compiler

**The LLM does exactly two jobs, both bounded; everything that produces a scope is deterministic.**

**Job A — intent resolution (LLM).** Input: plain-language request + the requester's *closed* candidate set (their responsibilities, tasks, holdings from the Company Model). Output: a typed selection — `{task_ids[], objective, out_of_scope_note}` — chosen from that candidate set only. It cannot emit a task that doesn't exist, cannot emit a scope, cannot emit a system. Latency class: streamed (conversational). Low-confidence or empty selection → the compiler asks one clarifying question (ADR-0009 listener contract), never guesses.

**Job B — prose (LLM).** Persona, purpose sentence, and instruction lines. Every generated instruction line must attach to one or more record IDs; a line whose citations don't validate is dropped before the proposal renders. Prose never widens capability — instructions are text, scopes are data.

**Everything between is a pure function.** The scope set is a join, not a generation:

```
capabilities  = ⋃ task.required_capabilities        (Company Model / System Catalog)
proposed      = expand(capabilities)                 → (system, resource_selector, action_class, field_set)
ceiling       = holdings(requester)                  (Capability service snapshot)
kept, removed = trim(proposed, ceiling, rulepack)
escalations   = rulepack.approvers_for(kept)
```

`trim` is the auto-trim control and it is a pure, versioned function with three removal reasons, each carrying its authority: `above_ceiling` (requester doesn't hold it), `rule_forbidden` (rule ID), `not_required_by_task` (duty-narrowing — this is the reason that produces a scope *smaller* than the entitlement ceiling and is the anti-Entra/Saviynt moment). It is tested like a compiler: golden fixtures (request, model snapshot, rule pack) → expected `(kept, removed)`, including the privileged-creator fixture. `trim_version` + its source hash are recorded on every compile.

**Re-derivability.** Each compile writes a `CompileRecord` pinning: request text hash, `model_snapshot_id`, `rulepack_version`, `catalog_version`, `holdings_snapshot_hash`, `prompt_template_version`, `llm_model_id`, and — critically — **the LLM's typed outputs stored as data**. Re-derivation replays the deterministic pipeline against the pinned snapshots and the recorded LLM outputs, and must reproduce the proposal hash bit-for-bit. The model is an *input*, not a step, so nondeterminism in the model never makes the control unverifiable. An auditor tests the derivation function once and re-runs it over the population.

The proposal, the citations, the delta, the trim list, and the rulings all append to the Company Model (signet.md, "Company Model binding"). An agent's existence is explainable from model records end to end.

---

## 2 · The notary service

**Queue.** One item per manifest version. Item state: `queued → ruled → signed | denied`. SoD at issuance: requester ≠ notary; scopes the rule pack marks protected require the second approver the rule names, resolved to a **person** via System Catalog app ownership + Organization delegation (with named deputy for unavailability, and approval expiry).

**Rulings are per scope, not per request.** `ScopeRuling{scope_id, verdict ∈ keep|narrow|deny, narrowed_fields[], reason, rule_ref, ruled_by, ts}`. Narrowing is field-level and is a *set intersection* on the scope's `field_set`, not free text — so the runtime can enforce it mechanically. Denials and narrowings are recorded with reasons; the issued manifest carries the full delta (proposed → issued) plus expiry.

**Signature binding.** Canonicalize the manifest (JCS) → SHA-256 → the **binding set** is the hash of: manifest body, each issued scope, each Authority Baseline entry relied on, `rulepack_version`, `catalog_version`, the system-prompt template version, and the model pin. The notary signs the binding-set root.

**Key custody is the real control.** The private key lives in the client's KMS (AWS KMS / Azure Key Vault / GCP KMS), asymmetric, sign-only. Instinct calls `Sign`; Instinct never holds key material. The advisor's inability to sign is enforced by *KMS key policy* — the grant lists only client notary principals — not by our application logic. That's what survives a security review. Two factors are captured per signature: a **WebAuthn assertion** (this human, present, on this content hash) and the **KMS signature** (this organization). Both are stored in the attestation.

**Ledger.** Append-only rows; `h_n = SHA-256(h_{n-1} ‖ canonical(entry))`. Checkpoints (chain head + count + timestamp) written periodically to customer-controlled WORM storage (S3 Object Lock / Azure immutable blob) and counter-signed. A **standalone verifier** — open format, no vendor dependency, single binary — recomputes the chain from an exported JSONL file and validates every signature against the client's KMS public keys. "If we disappear, your ledger still verifies." The tamper demo is this tool.

**Staleness engine.** At signing, the binding set becomes a reverse index: `record_id → attestation_ids`. Model/Memory publish a change feed; any change to a bound record marks dependents `stale`, appends a ledger event, re-queues for human re-approval, and applies the rule pack's stale posture for that agent class: `degrade` (read-only, consequential actions blocked) or `suspend`. Mover events are first-class: a role reassignment stales through the responsibility edge even though no entitlement changed. Staleness ≠ revocation — it marks, cascades, and opens a revocation task with a named time-to-revoke SLA.

---

## 3 · Runtime & harness

**Recommendation: the Claude Agent SDK is the execution kernel; we own the process.** Not Copilot Studio, not Slack Workflow Builder — the enforcement point must be ours, in-process, before every tool call. The SDK gives the tool loop, an MCP client, subagents, and a pre-tool permission callback; that callback is our PEP. Deployment posture is tenant-resident (Wesco §4 lever): the worker and gateway run in the client's cloud; only the control plane is shared.

**Manifest → running agent.** The **Issuance Bundle** is assembled at boot, never stored pre-baked:

1. Fetch attestation; verify KMS signature and chain position; check state ∈ `{signed, current}`. `stale`, `suspended`, `revoked`, `expired` ⇒ refuse to boot, emit receipt. **Nothing runs unsigned.**
2. Assemble the system prompt deterministically from a versioned template: purpose, persona, issued instruction lines *with their citations inlined*, prohibited-action list, escalation instructions, and the resolved corpus excerpts the citations point at (fetched by record ID at current version; a corpus change is a staleness event). The template version is in the binding set, so changing the template re-queues approval.
3. Register only the MCP servers the issued scopes require; install the tool allowlist.
4. Bind credentials by lease (§4).
5. Attach the trigger schedule.

**Model pinning.** `provider + model_id` sits in the manifest body, inside the binding hash. Changing the model is a manifest version bump and re-queues approval. Provider deprecation of a pinned model raises a staleness event, not a silent substitution.

**Triggers.** Declared in the manifest (`cron`, `event`, `mention`, `on_demand`), executed by our scheduler. Every firing re-validates attestation state before the first token — cached with a ≤60s TTL, invalidated immediately on revocation.

**Runtime-adapter boundary.** The manifest core stays portable (ADR-0003). Adapters implement a five-method port: `deliver(message)`, `ask(question) → answer`, `request_approval(gate) → decision`, `present(artifact)`, `resolve_identity(platform_user) → person_id`. Slack adapter first (Socket Mode app, SMB-native): channel and DM bindings, approval as Block Kit card, receipts as threaded replies. Copilot/Teams later reuse the same port. Platform-specific settings (channel IDs, workspace) live in a separate **Deployment Binding** record, signed as an addendum attestation referencing the manifest hash — governed, but not polluting the portable core.

---

## 4 · MCP topology

**A scope is `(system, resource_selector, action_class, field_set)`.** The System Catalog maps `system → MCP server + tool inventory + per-tool action class`. Compilation emits an allowlist entry per issued scope: `{server, tool, arg_predicates}` — e.g. `google-sheets-mcp / read_range` constrained to one spreadsheet ID with a column mask; `slack / post_message` constrained to `#wholesale`.

**All MCP traffic transits the Instinct MCP Gateway** (tenant-resident). Three enforcement layers, stated honestly:

- **L1 — our PEP (preventive, in our runtime).** SDK permission hook + gateway: tool not on allowlist ⇒ deny; args violating predicates ⇒ deny; response field masking/redaction for platforms with no column-level ACL. Every denial writes a receipt.
- **L2 — the platform (preventive, theirs).** Per-agent credential with the narrowest native scopes: Slack bot token scoped to named channels, Shopify custom app `read_orders` only, Google service account with delegation off, QuickBooks OAuth read-only. Whatever the platform can enforce, the platform enforces.
- **L3 — residual.** Anything neither can enforce is written into the manifest as a residual-risk line, and the notary's signature records that a human accepted it (ADR-0003).

**Credentials.** One identity per agent (`agent_id` as principal — never a shared human account, never the requester's token). Secrets in the client's secret manager. A **credential broker** issues **short leases** (≤24h, and never beyond attestation expiry); every refresh re-checks attestation state. This makes expiry *tied to attestation* by construction: stale or revoked ⇒ next refresh fails within the lease window.

**Kill switch.** One action: revoke lease → terminate live sessions → call platform revoke APIs where they exist → mark agent `revoked` → append ledger event → open a revocation task with SLA for any platform lacking a revoke API. Reachable from the Roster, the Register, and an API.

**Refusal receipt, end to end.** Agent attempts `gmail.send_message`. Gateway resolves tool → not in allowlist → matches prohibited-action entry P-4.1 → denies before any network call → appends:

```
{ receipt_id, ts, agent_id, manifest_hash, attestation_id,
  attempted: {server:"gmail-mcp", tool:"send_message", args_digest},
  outcome:"refused", basis:{type:"prohibited_action", rule_ref:"P-4.1", scope_id:null},
  enforced_at:"instinct-gateway", session_id, prev_hash, entry_hash }
```

The requester sees, in Slack: *"I drafted the reply but I'm not allowed to send it — Maya approved drafting only. The draft is in your Gmail drafts."* No internals (ADR-0009 rule 3). The auditor sees the chained record. Honest framing for enterprise: a refusal is a PDP record and is preventive *within our runtime*; blocking an agent that bypasses our runtime requires their PEPs (Entra CA, Purview, connector policy), which we configure and reconcile against.

---

## 5 · Runtime SoD & approval gates

**"May draft but never send"** is enforced three ways simultaneously: the allowlist contains `create_draft` and not `send_message`; the prohibited-action list names sending with its rule; the credential lacks the send scope where the platform allows that split. Belt, braces, and a receipt.

**Sequence-level SoD** — the Wesco gap. A rule form evaluated by the gateway over the ledger's action stream:

```
sod_rule: no principal may perform {create_vendor|modify_bank_details}
          then {approve_payment} on the same object within 30d
principal = agent_id ∪ owning_human   # agents inherit their owner's SoD identity
```

State lives in the ledger, so the check is a query over facts an auditor can re-run — "two in the morning, two individually allowed actions, one broken control." Violation ⇒ refusal receipt citing the SoD rule + escalation to the second approver the rule names.

**Approval gates** interpose on any tool whose action class is `consequential`. The gateway suspends the tool call, creates a `Gate` record, and the adapter renders it to the approver resolved from rule + System Catalog app owner (with deputy and expiry). The approver's decision is captured as a **WebAuthn assertion over the gate's content hash** — deliberately *not* the notary KMS key: issuance signing and per-action approval are different authorities. Timeout ⇒ deny by default. Resolution appends to the ledger and the executed call carries the `gate_id`. Rulings stay at issuance; gates are the narrow exception for consequential acts, so the notary never becomes the constraint.

---

## 6 · Value-ledger instrumentation

**One emitter, two views.** The post-run hook that writes the audit event also writes a `TaskOutcome`:

```
{ agent_id, manifest_hash, task_id, ts, objects_touched[], gate_ids[],
  outcome ∈ completed|partial|refused|failed,
  baseline_minutes, baseline_source ∈ client_confirmed|org_audit|needs_baseline }
```

`task_id` points at the Company Model task the agent was compiled from — which is why the org audit is a hard prerequisite: it already carries a client-stated frequency and duration per task, and that is a *recorded measurement* with provenance, not an invention. Where no baseline exists, the row emits `needs_baseline` and appears in the weekly report as a gap; any total containing one renders as a **floor** (ADR-0009 rule 5). Baselines are confirmed one-click in the weekly review digest — the ritual that already exists.

The weekly value report is a deterministic aggregation over `TaskOutcome`: tasks completed per agent, hours reclaimed (floor), gates approved/denied, refusals, and open baseline gaps. Same generation discipline as the Audit Register: generated, never assembled.

---

## 7 · Build order — smallest wired v0

**M1 · Ledger + signing spine (all real).** Append-only store, canonicalization, hash chain, WORM checkpoints, client-KMS signing with key policy excluding the advisor, WebAuthn capture, and the standalone verifier + tamper demo. *Stub:* everything upstream — attestations are created from fixture manifests. Nothing else is worth building before this verifies.

**M2 · Compiler core (real deterministic, real fixtures).** Join, `trim`, escalation resolution, CompileRecord + re-derivation harness, golden-fixture suite including the privileged-creator case. *Stub:* intent resolution is a fixture map. Ship the re-derivation CLI here — it's the answer to "who tests the control."

**M3 · Notary service (real).** Queue, per-scope keep/narrow/deny with field-level narrowing, delta view, signature over the binding set, staleness engine with reverse index + change feed + degrade/suspend postures + revocation tasks. *Real:* LLM intent resolution now lands on top of M2. *Stub:* mover events fed from a manual trigger until ServiceNow/HRIS is wired.

**M4 · Runtime v0, read-only (real end to end).** Agent SDK worker, boot-time attestation verification (refuse if unsigned/stale), deterministic system-prompt assembly with inlined citations, MCP gateway with allowlist + arg predicates, Slack adapter, credential broker with ≤24h leases, kill switch, refusal receipts. Exactly one MCP server (`google-sheets-mcp`, read-only) and one agent class. *Stub:* scheduler is cron-only.

**M5 · Consequential actions.** Draft-only Gmail scope, approval gates with WebAuthn decisions and deny-on-timeout, sequence-SoD rule engine on the AP/SOX seed, deployment-binding addendum attestations. This is where the governance story becomes demonstrable rather than architectural.

**M6 · Value ledger + register generation.** `TaskOutcome` emitter, baseline confirmation in the weekly review, weekly value report with floors and gaps, Agent Audit Register generated from the ledger with export timestamp and visible exceptions.

Standing invariants across all six: the advisor never holds a signing key (KMS policy, not code); no agent boots without a verified current attestation; every refusal, gate, stale mark, and revocation is a chained ledger event; and any number that isn't measured renders as a gap.