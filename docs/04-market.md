# 04 — Market

Where Instinct sits, who it will be compared to, and what only it does. Qualitative by design —
numbers date fast and belong in sales material, not the system of record.

## The landscape, and where each neighbor stops

| Category | Examples | What they do well | Where they stop |
|---|---|---|---|
| Forward-deployed data/AI platforms | Palantir Foundry/AIP | Ontology + governance at enterprise scale; FDE delivery motion | Enterprise price and delivery weight; nothing runnable by a salesperson in an SMB/mid-market sales call |
| AI transformation consulting | Big-4, McKinsey/QuantumBlack, 8090-style boutiques | Diagnosis quality, exec trust | Expertise stays in consultants' heads; deliverables are decks that decay; doesn't scale past headcount |
| Agent platforms & builders | Copilot Studio, CrewAI, LangGraph, Relevance | Building and running agents | Automation-first: assume you already know *which* agent to build and who's accountable; no diagnosis, thin governance |
| Process mining / ops intelligence | Celonis | Finding process friction from system logs | Needs mature system data; no people/authority model; insight ≠ governed intervention |
| Knowledge & enterprise search | Glean, Notion AI | Retrieval over what's written down | A better search over an illegible company is still an illegible company; no model, no constraint, no action loop |
| Org & people tooling | ChartHop, org-chart tools | Who reports to whom | Stops at structure — no responsibilities→tasks→scopes chain, so nothing downstream can be governed by it |
| AI governance / GRC | Credo AI, GRC suites | Policy and compliance frameworks | Governance detached from a live operating model and from the agents doing the work |

Two adjacent motions matter most competitively: **consultancies** (who have the diagnosis but
can't productize it) and **agent platforms** (who have the agents but skip the diagnosis).
Instinct's bet is that the durable position is the bridge between them.

## What only Instinct does

1. **The sales call populates the ontology.** The Diagnostic is forward deployment compressed into
   the wedge engagement — the client watches their company model come into existence during the
   first conversation. Nobody else's onboarding *is* their product.
2. **Salesperson-runnable expertise.** BIC templates, generated call questions, and computed
   constraint hypotheses put the expert in the software. Consulting quality, channel economics.
3. **Constraint-first prescription.** No automation is proposed until business + people + systems
   are mapped and the constraint is agreed. This is the discipline that makes the automations
   worth buying — and the anti-pattern every automation-first competitor is stuck in.
4. **The authority chain.** Every agent traces to a named human, explicit scopes, a governing
   rule, and a signed attestation. This is what makes agents sellable to a skeptical or regulated
   buyer, and it requires the org audit nobody else performs.
5. **Runtime-agnostic delivery.** Manifests export to the client's existing stack. We don't fight
   Microsoft or Slack for the runtime; we govern what runs there.
6. **The living model as the deliverable.** Not a report — a maintained operating model with a
   weekly review loop. The longer it runs, the more valuable it is and the harder it is to rip out.

## What compounds

- **BIC template library** — every vertical served makes the next diagnostic in that vertical
  sharper and cheaper; templates are content with software margins.
- **Cross-client benchmark deltas** — anonymized, per-vertical: where companies actually gap
  against best-in-class. Over time this is proprietary market intelligence no consultancy can
  match at our cost.
- **The manifest + attestation corpus** — evidence of governed agent operations; exactly the
  asset an identity/security or platform acquirer lacks.
- **The advisor channel** — distribution that grows without our headcount.

## Honest risks

- **Platform incumbents** (Microsoft, Salesforce, ServiceNow) adding "good-enough" agent
  governance natively. Mitigation: cross-runtime coverage and the diagnostic wedge they won't do.
- **Consultancies productizing internally.** Mitigation: channel speed and the template library's
  head start; their incentive structure (billable hours) fights their own productization.
- **The diagnosis is only as good as the template.** A weak vertical template produces vibes with
  a score. Mitigation: template authoring is a first-class craft with an explicit quality bar
  ([specs/diagnostic.md](specs/diagnostic.md)).
- **Buyer skepticism of "AI audits."** The category has been cheapened. Mitigation: the visual
  session shows the work; the benchmark alone is worth the call.
