# Pipelines & Integrations — Instinct v0 Design

> **Design of record** — produced 2026-08-05 in the backend-definition pass (one of three
> parallel deep-design passes: data model, agent runtime, pipelines). The synthesis and the
> cross-cutting normalizations live in [docs/07-backend.md](../07-backend.md) — **where this
> doc and 07-backend disagree, 07-backend wins.** Known normalization affecting this doc:
> `recordFact()` here **is** the `assert()` RPC of the
> [data-model spec](backend-data-model.md) — one function, one write path; `assert()` is the
> canonical name. Product code lands in `advisor-os`
> ([ADR-0008](../adr/0008-instinct-repo-is-docs-only.md)).


Scope: the backend that turns the clickable demo into a wired product. Product code lands in `advisor-os` (ADR-0008); this is the design of record.

## 0. Platform choices (decided)

| Concern | Choice | Why |
|---|---|---|
| Workflow engine | **Inngest** (durable functions, TS, hosted) | Steps are the retry/memo unit; fan-out, concurrency caps, cancellation, and event triggers out of the box. No cluster to run. Migrate to Temporal only when a workflow needs >24h human-in-loop signals at scale. |
| Store | **Supabase Postgres** | Facts are append-only rows with provenance; pgvector for retrieval anchors; Row-Level Security per workspace. |
| Crawl/search | **Firecrawl** (site → markdown) + **Exa** (neural search: competitors, communities, job posts) | One `SourceAdapter` interface behind both, so adapters swap without touching pipelines. |
| Reviews | Google Places API (+ per-vertical adapter later) | Deterministic, licensed, cheap. |
| LLM | Anthropic API — Haiku-class for extraction volume, Sonnet-class for briefs/questions/add-on docs, Opus-class only for the constraint narrative | Cost is dominated by extraction; quality is dominated by synthesis. |
| Transactional email | **Resend** + React Email | Gmail API is for advisor-identity threads, not product mail. |

**Universal rule enforced in code, not prose:** every write to the model goes through `recordFact()`, which rejects any claim lacking (a) a resolvable source (URL + retrieved-content hash, or transcript id + timestamp span), (b) a confidence, (c) a lifecycle. There is no other write path. This is how "never invent a number" (ADR-0009) becomes a type error rather than a habit.

---

## 1. Research pipeline

**Trigger:** `intake.submitted` (company, URL, contact, engagement type, pasted correspondence).

**Durable steps** (Inngest, one workflow `research.run`):

1. **Normalize** (deterministic) — canonicalize domain, resolve redirects, detect business type from site + SIC-ish heuristics, select `bic_template_id`. LLM only picks the template when heuristics tie.
2. **Gather, fan-out with concurrency 8** — site crawl (cap 40 pages), about/pricing/case-study pages, Google reviews (cap 200, most recent), careers page + Exa job-post search, Exa competitor set (3–5 direct + 1–2 BIC candidates), Exa community search (forums/subreddits/groups), macro search for the vertical. Each returns **raw source records** (url, fetched_at, content hash, markdown) written before any LLM sees them. Re-runs dedupe on hash.
3. **Extract claims** — per source, one Haiku-class call with a strict tool schema emitting the `precall_brief.json` fact shape: `claim, domain, bmc_section, source_url, quote_span, confidence, lifecycle:"unverified"`. Extraction is per-source so every claim is physically bound to one document; cross-source synthesis is a later, separate step that may only *cite* claim ids.
4. **Resolve & score** (deterministic) — dedupe claims by embedding + normalized subject; confidence = f(source class, corroboration count, recency). Public site = medium; corroborated across two independent classes = high; single review mention = low.
5. **Map to canvas** — claims already carry `bmc_section` from extraction; a deterministic coverage matrix computes per-section `unverified_count` and `coverage_gap`.
6. **Generate questions** — Sonnet-class, input = coverage gaps + BIC template's `delta_questions` + low-confidence claims. Every generated question must carry `lineage`: the claim id or the empty section it exists because of. Questions without lineage are dropped.
7. **Candidates & brief** — bottleneck candidates raised only where ≥2 independent signals converge on one value-chain step. **No signal ⇒ no candidate** — the workflow emits `candidates: []` and the UI shows the honest empty state; it never asks the LLM to "pick one anyway." Brief renders deterministically from the fact set; prose is limited to per-section summaries that cite claim ids.

**Envelope:** p50 3 min, p95 7 min wall clock (it runs while the advisor finishes intake). Cost budget **$2.50/run**, hard-capped: ≤60 fetches, ≤400k extraction tokens, ≤6 synthesis calls. The workflow stops and ships a partial brief on cap breach rather than overrunning — a partial brief with honest gaps is the product's whole thesis.

**LLM vs deterministic:** LLM does extraction, question generation, section summaries. Deterministic does fetching, dedupe, confidence math, coverage, candidate thresholds, brief assembly. No number reaches a screen from a model.

---

## 2. Live-session capture pipeline

**Transcript source:** Fireflies is the *system-of-record* transcript and post-call trigger, but it is not a reliable low-latency stream. So: **Deepgram streaming** from the advisor's browser (advisor consents, client consent captured at session open) for passes 1–2; **Fireflies webhook** for pass 3. If Deepgram fails mid-call, the session degrades to Fireflies-only and pass 3 carries the load — exactly as the spec requires.

**Pass 1 — live drafts.** Rolling window of the last ~90s, flushed on 4s of silence or 350 new tokens, whichever first. Haiku-class, one call per flush, emits `fact_proposal` rows tagged with the currently-open unit (canvas section / chain step / person / system) and a transcript timestamp span. **Latency budget: partial words on screen <400ms; a draft card visible ≤6s after the utterance closes; hard drop of the flush at 10s** (never queue-behind — a late card is worse than a missing one, because the advisor has moved on). Cards are proposals only; the listener never answers for the client.

**Pass 2 — section close.** When the advisor closes a unit, a sweep runs over that unit's full time window (typically 4–6 min of transcript), reconciling drafts into a deduped proposal set and marking constraint signals where a proposal matches the template's `throughput_link`. Budget **≤8s** — it runs behind the advisor's scoring interaction.

**Pass 3 — post-call full re-parse.** On Fireflies `transcript.completed`: segment by unit time windows first, then use each unit's questions + vocabulary as retrieval anchors (pgvector over transcript chunks) to catch out-of-order content. Unmatched content goes to the **unsorted review queue** in Memory — never dropped, never misfiled. Budget ≤5 min.

**Confirm → write.** `fact_proposal` is a separate table from `fact`. Advisor ✓ promotes (`lifecycle: current`, provenance = transcript id + span + speaker), ✕ writes a `rejected` fact (kept — rejection is intelligence). Nothing auto-promotes, ever. Pre-call unverified facts are confirmed/rejected through the same endpoint.

---

## 3. Maintenance & refresh

- **Weekly review intake** — Fireflies webhook on the recurring review meeting → pass-3 parser with a *review* extraction schema (decisions, changes, blockers, throughput numbers stated) → proposals into the advisor/operator review queue.
- **On-demand refresh** (`Research refresh`, `Market status`, `Macro signals` buttons on the model) — re-runs a *scoped subset* of the gather step, then **diffs against the last source snapshot by content hash**. Only changed material goes to extraction (typical refresh cost <$0.40). Every resulting claim enters as `unverified` — a refresh never silently updates a verified fact.
- **Conflict detection** (deterministic) — on every write, match on normalized (subject, predicate); differing object with both sides `current` opens a `conflict` record naming both facts, both sources, both dates. Conflicts surface on Home and in the weekly review agenda; they are never auto-resolved by recency.
- **Staleness** — TTL per fact class (headcount 90d, pricing 60d, competitor set 120d, reviews 30d, org 180d, verified-on-call strategy facts 365d). A nightly job moves expired facts to `stale` and populates the owner's review queue. Stale is a state, not a deletion.

---

## 4. Delivery pipelines

- **Captured-model email** — fires on `diagnostic.completed` from the order form. Deterministic HTML render (React Email) of canvas + chain + org + systems + constraint verdict, sent via Resend from the advisor's verified sending domain, reply-to the advisor. Same renderer, one template flag, produces the **Markdown export** (agent-readable take-home) and the HTML export. One renderer, three outputs — the export never drifts from the email.
- **Booking hook** — Cal.com embed on the reveal screen; `booking.created` webhook writes a Decision record ("findings walk-through booked") and schedules the pre-call refresh 24h ahead.
- **Weekly value report** — Friday 15:00 client-local, Inngest cron per workspace. The managed agent reads the ledger (Sheets), the week's completed agent runs, and the client-confirmed time baselines; writes (a) a new ledger row set, (b) a Slack post in the shared channel with the week's hours saved and what's queued, (c) a `value_report` artifact in the workspace. **Baselines are client-confirmed, never estimated:** the agent posts a Block Kit prompt ("This ran 34 times. Before, roughly how long did one take?"), and the reply is written as a fact with provenance = Slack message permalink. Un-baselined automations show hours as `—`, not a guess.

---

## 5. Add-on workflow harness (one harness, three workflows)

Do not build three pipelines. Build the **Framework Run** contract (CONTEXT: a Framework reads model variables and writes typed variables plus a human artifact) and register Watering Holes Map, Content OS, and Positioning Sprint as manifests on it.

```yaml
framework:
  id: watering-holes-v1
  preconditions:            # gate: refuses to run on a thin model, honestly
    requires_facts: [customer_segments.icp, offers.primary, geography]
  inputs:                   # typed selectors into the Company Model
    icp: fact_query(bmc_section=customer_segments, lifecycle=current)
  steps:                    # same durable step kinds as research
    - gather: exa.communities(icp, geo) | exa.newsletters | reviews
    - extract: claim_schema(watering_hole)
    - synthesize: artifact(template=watering-holes.md)
  outputs:
    artifact: {format: [md, html], destination: [workspace, drive]}
    variables: [watering_holes[], prospect_catalog[]]
    facts: {lifecycle: unverified, provenance: "framework:watering-holes-v1@<run_id>"}
```

Everything shared: the source adapters, `recordFact()`, the cost/latency caps, the no-signal-no-claim rule, run history, and the artifact renderer (same one as the export/email). What differs per add-on is a manifest and a prompt bundle — content, not code. Content OS reads the value-equation variables the Positioning Sprint writes; because both write *typed variables*, the second workflow gets smarter from the first with zero integration work. Outputs land as unverified facts requiring advisor publish, so an add-on can never quietly rewrite the verified model.

---

## 6. Integration inventory

| Integration | Mechanism | Direction | Stage |
|---|---|---|---|
| **Slack** (shared operator+client+agent channel, Slack Connect) | Slack app: Bot token + Events API webhook + Block Kit interactivity | both | **v0** |
| **Fireflies** | REST/GraphQL API + webhook on transcript completion | in | **v0** |
| **Deepgram** (live transcription) | Browser WS → our relay | in | **v0** |
| **Google Sheets** (value ledger, human-readable SoT) | Sheets REST API, service account + per-workspace domain-wide share | out (agent writes) | **v0** |
| **Resend** (email delivery) | REST | out | **v0** |
| **Cal.com** (booking) | Embed + webhook | both | **v0** |
| **Firecrawl / Exa / Google Places** | REST behind `SourceAdapter` | in | **v0** |
| **Google Drive** (artifact delivery, corpus intake) | Drive REST API, same service account | both | **v1** |
| **Stripe** (order form) | Checkout/Payment Links + webhook | both | **v1** — beta cohort has the fee waived; take manual invoices until the first paid order |
| **Gmail** (advisor-identity threads, correspondence intake) | OAuth per advisor, REST | both | **v1** |
| **Google Calendar** | REST | both | **v1** |
| **MCP servers** (client-side systems, per System Catalog) | MCP | both | **later** — these are for *issued agents*, and belong to the Phase-5 governance chain, not v0 pipelines |
| CRM/HubSpot, LinkedIn, per-vertical review sites | — | — | **later** |

Rule: first-party integrations are **REST + webhook** in v0. MCP is reserved for what governed client agents touch at runtime, where scopes and attestations apply. Mixing the two collapses a governance boundary we spent ADR-0011 drawing.

---

## 7. Wiring order — first end-to-end slice

1. **Schema + `recordFact()`** — Supabase: `workspace, source, fact, fact_proposal, conflict, run, artifact`. Append-only, provenance-required, RLS. Nothing else starts until a fact cannot be written without a source.
2. **Inngest + one adapter** — stand up the engine with `research.run` calling *only* Firecrawl on the client's own site. Real crawl, real claims, real confidence, one source class. Proves durability and the fact contract.
3. **Widen gather + question generation** — add Exa, reviews, job posts; add coverage matrix, question lineage, candidate thresholds. **Ship the real Research Brief screen reading live data.** Slice's first honest test: run it on a company with a thin footprint and confirm zero candidates appear.
4. **Simulated call** — replay a canned Fireflies transcript through passes 2 and 3 against a real BIC template; advisor confirm/reject writes real facts. (Pass 1 / Deepgram deferred — it's a latency problem, not a correctness problem, and the model writes are identical.)
5. **Captured-model email + export** — one renderer, three outputs, sent through Resend on `diagnostic.completed`. This is the first thing a real client receives.
6. **Slack channel + managed agent** — Slack app, one shared channel per workspace, agent posts the weekly summary and asks for time baselines with Block Kit confirms; replies written as facts with permalink provenance.
7. **Sheets value ledger** — agent writes the ledger tab Friday; ledger rows mirror to `fact` so the Sheet stays the human-readable face of data the model owns, not a second truth.
8. **Framework Run harness + Watering Holes Map** — first add-on on the shared contract, proving the harness before Content OS and the Positioning Sprint are authored as manifests.

**Stays mocked through this slice:** live transcription (step 4 uses recorded transcripts), Stripe (manual invoice), Drive delivery (email attachment + in-app), org-chart roster intake (manual entry), agent *issuance* and the Signet chain (demo remains the reference), all client-side MCP connections, and Content OS / Positioning Sprint content.

**Done means:** a real company name goes in one end; a sourced brief, a section-tagged fact set from a transcript, a real email in a real inbox, and a Friday Slack post backed by a real Sheet come out the other — with every number on every screen traceable to a URL or a timestamp.