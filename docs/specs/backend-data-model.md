# Instinct backend — data model & event architecture

> **Design of record** — produced 2026-08-05 in the backend-definition pass (one of three
> parallel deep-design passes: data model, agent runtime, pipelines). The synthesis and the
> cross-cutting normalizations live in [docs/07-backend.md](../07-backend.md) — **where this
> doc and 07-backend disagree, 07-backend wins.** Known normalization affecting this doc:
> notary signing is client-KMS + WebAuthn per the
> [runtime spec](backend-agent-runtime.md) §2 — the browser-WebCrypto note in §4 below is
> superseded. Product code lands in `advisor-os`
> ([ADR-0008](../adr/0008-instinct-repo-is-docs-only.md)).


## Design stance

Three commitments decide everything below. **(1) One model, one database.** The Company Model is the center of gravity ([03-architecture](../03-architecture.md)) and the product's core join — `task × holdings × capabilities` — crosses four services. Splitting storage by service breaks that join for an org-chart-sized win. Services are code and API boundaries, not schemas. **(2) Provenance is a write path, not a column discipline.** There is exactly one way to change the model: `assert()`. It appends an assertion and updates a projection row in one transaction. Nothing bypasses it, so nothing lacks provenance. **(3) Governance records are append-only and hash-chained; everything else is a projection you can rebuild.**

---

## 1 · Canonical entity catalog

All entities carry `workspace_id`, `id`, `created_at`, `content_hash`, `version`, `head_assertion_id`. "Owner" = owning service (Component Register's eleven).

| Entity | Key fields | Lifecycle | Owner |
|---|---|---|---|
| **Workspace** | client_org, engagement_type, stage, notary_grant_id, corpus_ready, retention_policy | `provisioned → diagnostic → operating → archived` | Model |
| **Person** | display_name, idp_subject, employment_status, reports_to, is_advisor_side | `provisional → active → departed` (departure is an invalidation event, never a delete) | Organization |
| **Responsibility** | person_id, domain, statement, approval_rights[], recert_due | `asserted → confirmed → reassigned → retired` | Organization |
| **Task** | responsibility_id, verb, object, frequency, required_scope_refs[] | `asserted → confirmed → automated → retired` | Organization |
| **Holding / Entitlement** | principal_id, system_entry_id, scope_key, grant_source (`idp|interview|derived`), data_classes[], expires_at, revocation_path | `discovered → reconciled → revoked → expired` | Organization (Authority Baseline) ⟂ reconciled against Capability |
| **SystemCatalogEntry** | kind (`app|api|mcp|integration`), vendor, owner_person_id, scopes[], data_class_tags[], last_scan_at, drift_state | `catalogued → owned → deprecated` | Capability |
| **Credential** | system_entry_id, principal_id, type (`service_account|oauth|key`), expires_at, rotated_at, revoked_at | `active → expiring → revoked` | Capability |
| **FactRecord (Assertion)** | claim, domain, source_ref_id, confidence, sensitivity, stated_by, review_by, links[], written_by, write_authority | `unverified → current \| experiment \| plan \| rejected \| superseded` — append-only | Memory (writes brokered for all services) |
| **CompanyModel section** | framework_id, section_key, narrative_assertion_ids[], delta_score 0–3, constraint_signal | follows its assertions | Model |
| **FrameworkVariable** | framework_id, key, type, value, unit, derived_from[] | `unset → set → stale` | Framework |
| **Constraint / QueueItem** | statement, measure_id, throughput_link, rank, status | `candidate → NOW → relieved → retired` (retiring promotes rank+1) | Gap |
| **Intervention** | constraint_id, kind (`agent|process|role|measure|integration`), owner_person_id, expected_effect | `prescribed → accepted → in_flight → done → abandoned` | Gap |
| **AgentManifest** | purpose, persona_ref, instructions, tool_refs[], scope_grants[], prohibited_actions[], owner_person_id, approver_person_ids[], expiry, **compile_citations[]**, trim_log[] | `compiling → proposed → ruled → issued → suspended → retired` | Agent (compiled), Governance (ruled) |
| **Deployment** | manifest_id, runtime (`copilot|slack|hermes|buzz`), adapter_version, **provider, model, model_version**, deployed_at, stop_procedure, last_stop_test_at | `exported → live → paused → revoked` | Governance → adapters |
| **Attestation** | subject_hash_set (jsonb of `{manifest, scopes[], authority_entries[], rule_pack}` hashes), ruling per scope (`keep\|narrow\|deny`), signer_person_id, signature, pubkey_ref, prev_hash, chain_seq | `signed → stale → superseded → revoked` (state via appended `attestation_event`) | Governance |
| **AuthorityGrant** | grantor_person_id, grantee_person_id, grant_type (`notary\|deputy\|second_approver`), scope_domain, recert_due | `granted → recertified → lapsed → revoked` | Organization / Governance |
| **RulePack / Rule** | pack_id, rule_key, text, corpus_document_id, requires_second_approver, blocked_fields[] | `draft → active → superseded` | Governance |
| **Receipt / RefusalRecord** | deployment_id, attempted_action, refused_under_rule_id, attestation_id, occurred_at, pdp_only bool | immutable | Governance |
| **EvidenceLedgerEntry** | event_type, subject_ref, payload jsonb, prev_hash, seq | immutable, hash-chained per workspace | Governance |
| **CorpusDocument** | title, uri, sha256, ingested_at, sensitivity, chunk_index_ref, review_by | `ingested → current → stale → superseded` | Model (stored), Memory (freshness) |
| **ValueLedgerEntry (Measurement)** | measure_key, period, `value numeric NULL`, unit, status (`measured\|unmeasured\|estimated`), method, source_ref_id, constraint_id | `recorded → superseded` | Maintenance / Gap |
| **ReviewSession** | kind (`diagnostic\|weekly`), transcript_ref, opened_at, published_at, changeset_id, attendees[] | `open → captured → proposed → published \| abandoned` | Session (diagnostic) / Maintenance (weekly) |
| **RiskAssessment** | manifest_id, annex_iii_category, affected_groups[], impact_domains[], dpia_status, assessor_person_id, reviewed_at | `draft → approved → overdue` | Governance |
| **ControlTest** | manifest_id, kind (`accuracy\|bias\|prompt_injection\|security`), result, evidence_ref, run_at | immutable | Governance |
| **Incident** | manifest_id, category, detected_at, affected, suspended bool, root_cause, corrective_action, notified_at | `open → contained → remediated → closed` | Governance |
| **ControlException** | rule_id, subject_ref, reason, accepted_by, expires_at | `open → expired → closed` | Governance |

Sensitivity label and `review_by` are inherited by every assertion-backed entity; `review_by` is what makes Memory a queue rather than a ritual.

---

## 2 · Provenance implementation

**Two tables carry it all.**

```sql
source_ref(id, workspace_id, kind, uri, corpus_document_id, content_sha256,
           captured_at, captured_by, transcript_span jsonb)   -- span = {start_ms,end_ms,unit_tag}
assertion(id, workspace_id, subject_type, subject_id, field_path, claim jsonb,
          source_ref_id, confidence numeric, lifecycle, sensitivity, stated_by,
          review_by, write_authority, review_session_id, supersedes_id, created_at)
```

Entities are ordinary projection rows. Each carries `head_assertion_id` per material field group and a `content_hash = sha256(JCS(canonical_payload))` (RFC 8785 canonical JSON, so hashes are stable across languages and adapters). Rebuilding any projection from `assertion` alone must be possible — that is the append-only guarantee, and the export path uses it.

**Why writes don't hurt.** All mutation goes through one RPC: `assert(subject, patch, provenance)`. Ingest channels supply provenance by default — session capture stamps `{kind:'call', transcript_span, stated_by}` from the open section window; research stamps `{kind:'public', uri, confidence}`; the Strategist stamps `{kind:'derived', derived_from:[assertion_ids]}`. A human editing a field in the UI gets `{kind:'ui', captured_by:person}` free. The only field a caller must think about is `confidence`, and only for `kind in (public, derived)`. No provenance ⇒ the function raises; there is no back door.

**Citations are edges, not prose.** `citation(from_type, from_id, from_path, to_type, to_id, to_hash)`. A compiled manifest line cites a Task, a Responsibility, a SystemCatalogEntry scope, or a Rule — by ID *and* the hash it read. This satisfies signet.md item 2 and doubles as the staleness dependency graph (below), which is why it is one table and not two.

**Rejection is retention.** `lifecycle='rejected'` supersedes but never deletes; a rejected public claim stays queryable as intelligence.

---

## 3 · Event architecture

**Ledger.** `evidence_ledger` is append-only, hash-chained per workspace (`prev_hash`, `seq`), written by a trigger from a transactional outbox so an event can never exist without its data (or vice versa). Consumers read via Postgres `LISTEN/NOTIFY` in Phase 1; the outbox shape survives a move to a broker without schema change.

**Staleness invalidation engine.** The dependency graph is the `citation` table plus attestation `subject_hash_set`. When any entity version bumps:

1. `assert()` recomputes `content_hash` and emits `model.entity.versioned{subject, old_hash, new_hash}`.
2. A recursive CTE walks `citation` edges *upward* — `WHERE to_id = subject AND to_hash <> new_hash` — to every dependent, transitively (manifest → attestation; rule pack → every attestation citing it; person departure → responsibilities → tasks → manifests → attestations).
3. Each affected attestation gets an appended `attestation_event{type:'stale', cause_subject, cause_hash_delta}` and a `re_approval_queue_item`. The attestation row is never mutated; state is a fold over its events.
4. `attestation.staled` is published; Governance surfaces the queue; Memory raises freshness flags.

Staleness is therefore *derivable* — you can recompute the entire stale set from hashes at any time, which is the property an auditor cares about (approval was kept current, not merely granted).

**Weekly-review publish as one transaction.** A `ReviewSession` accumulates `proposed_change` rows (patch + provenance + proposer, from transcript extraction or in-meeting edits). `publish(review_session_id)` runs one Postgres transaction that: inserts all assertions with a shared `changeset_id`; bumps all projections; emits a single `model.revision.published{changeset_id, entity_hashes[]}`; then runs the staleness cascade **once over the batch**, producing one consolidated re-approval queue rather than N notifications. Abandoning a session discards proposals without touching the model. This is what makes the review an *agreed* transaction: the client sees a diff, approves the diff, and one revision lands.

**Add-on workflows** (Frameworks, Strategist, Gap re-ranking, adapters) consume events, never poll. `model.revision.published` re-runs framework variable derivation; `constraint.promoted` triggers prescription refresh; `measurement.recorded` updates Home. Derived outputs write back through `assert()` with `kind:'derived'` and `derived_from` — so inferred stays visibly distinct from verified, all the way to the UI.

---

## 4 · Storage recommendation

**One Postgres database, one primary schema (`core`) plus `ledger` and `audit`.** Not schema-per-service: the compile join and the register both span services, and eleven schemas buys namespace hygiene at the cost of the product's central query. Service ownership is expressed as a column (`owning_service`) and enforced by grants on write functions, not by DDL walls.

**Multi-tenancy: `workspace_id` on every row + RLS, single database.** Rationale: workspaces are small (hundreds of people, thousands of facts), advisors legitimately hold portfolio views across many workspaces, and schema- or database-per-client makes migrations O(clients) and cross-workspace BIC template learning impossible. RLS policies key on a JWT claim `workspace_id` plus `role in (operator, notary, advisor)`. Two hard policies: an advisor principal may `SELECT` broadly but is denied `INSERT` on `attestation` by policy *and* by a check constraint requiring the signer to hold an active client-side `AuthorityGrant` — ADR-0011 enforced in the database, not in a controller. Signatures themselves are generated client-side (WebCrypto keypair in the notary's custody); the server stores signature + public key reference and has no key material, so the platform structurally cannot sign on a client's behalf.

**Exportability is a product feature, not an escape hatch.** `export_workspace(workspace_id)` emits a signed bundle: (a) full JSON of all entities and the complete `assertion` + `source_ref` tables, (b) the Markdown Company Model (the diagnostic take-home, agent-readable), (c) the evidence ledger with its hash chain and verification script, (d) manifests in canonical runtime-agnostic form. Verifiable offline. Ship this before the first paying client, and say so in the sales motion.

Sensitivity labels are enforced by column-level RLS on `assertion.claim` for `restricted`, plus redaction in export unless the exporter holds the label.

---

## 5 · API surface sketch

Sync where a human waits; events everywhere else. Services expose HTTP; Model is the only writer to `core`, brokered by `assert()`.

| # | Endpoint / event | Signature | Notes |
|---|---|---|---|
| 1 | `POST /model/assert` | `{subject, patch, provenance, confidence?} → {assertion_id, entity_hash, version}` | The single write path. Batchable. Sync. |
| 2 | `POST /reviews/{id}/publish` | `{changeset_id} → {revision_id, applied:[...], staled_attestations:[...]}` | One transaction; the weekly-review commit. Sync, then async cascade. |
| 3 | `POST /agents/compile` | `{requester_person_id, request_text} → {manifest_draft, citations[], trims[{scope, reason, ceiling_source}]}` | Reads task × holdings × capabilities from the model. Latency budget: streamed. |
| 4 | `POST /governance/attestations` | `{manifest_id, rulings[], subject_hash_set, signature, pubkey_ref} → {attestation_id, chain_seq}` | Rejects if any hash in the set is stale (re-read required). Client-signed. |
| 5 | `POST /governance/receipts` | `{deployment_id, attempted_action, rule_id, occurred_at} → {ledger_seq}` | Runtime refusal ingest; adapters call this. |
| 6 | `GET /audit-register?as_of=` | `→ {rendering_id, snapshot_hash, sections[], gaps[]}` | Pure derivation (§6). |
| 7 | `GET /workspace/{id}/export` | `→ signed bundle` | Anti-lock-in. |
| 8 | Events | `model.entity.versioned` · `model.revision.published` · `attestation.staled` · `constraint.promoted` · `agent.refusal.recorded` · `measurement.recorded` | Outbox → NOTIFY. |

---

## 6 · The audit register as a pure view

`GET /audit-register` is a materialized view over the catalog — zero authored content. Section by section: **executive inventory** = `count(*) group by manifest.state, risk_assessment.annex_iii_category, department` joined to open `Incident`, open `ControlException`, and overdue `review_by`. **Identity/ownership** = AgentManifest + Person + AuthorityGrant. **Authority & permissions** = scope_grants → SystemCatalogEntry + Holding + Credential expiry. **Human oversight** = AuthorityGrant + Responsibility. **Operational evidence** = EvidenceLedgerEntry + Receipt filtered to the audit window. **Lifecycle** = attestation event fold + recert dates. Every cell resolves to a query or renders as an explicit gap — never a number nobody measured (ADR-0009). The rendering itself is persisted as a `RegisterRendering{as_of, snapshot_hash, generated_from_ledger_seq}` so the register is re-derivable and itself attestable evidence.

**What the register demanded that a naive catalog would have missed** — these are in the catalog above precisely because the register forced them:

1. **Provider / model / model version** belongs on **Deployment**, not AgentManifest. Manifests are runtime-agnostic (ADR-0003); the model version is a property of where it runs. Without this split the register either can't answer question 5 or the manifest schema absorbs runtime fields and breaks the ADR.
2. **RiskAssessment** — Annex III classification, affected groups, DPIA status. Not derivable from any model entity; it is a first-class human judgement record.
3. **ControlTest** — accuracy, bias, prompt-injection, security results with evidence refs.
4. **Incident** and **ControlException** — the register's "open incidents and exceptions" line has no source otherwise.
5. **Credential** as its own entity with `expires_at` / `revoked_at` — Holding alone can't answer "credential expiration and revocation status."
6. **`Deployment.stop_procedure` + `last_stop_test_at`, and `Holding.revocation_path`** — auditor question 6 ("can every agent be immediately stopped?") needs *evidence the kill path was tested*, not an assertion that one exists.
7. **TransparencyDisclosure** (Article 50): `{deployment_id, disclosure_text, surface, last_verified_at}` — add as a small entity under Governance.
8. **`AuthorityGrant.training_evidence_ref`** — "evidence the overseer has appropriate authority *and training*."
9. **Retention fields**: `Workspace.retention_policy` and `Deployment.log_retention_days`.

Everything else the register asks for is already a join over the catalog. That is the completeness test passing.