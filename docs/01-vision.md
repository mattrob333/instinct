# 01 — Vision

## The problem

AI advice and AI action are only as reliable as the company's operating model. Most companies are
**illegible** — to outsiders, to AI, and usually to themselves: knowledge lives in heads and
scattered tools, responsibilities are implicit, nobody can say with confidence what the current
constraint on growth actually is. Dropping automation into an illegible business produces
plausible-sounding work aimed at the wrong problem.

Every AI vendor is trying to bring AI to the business. **Instinct brings the business to AI** —
it makes the company legible first, and only then prescribes what should change.

The long-form version of this argument is Matt's framing essay,
[*Nobody Is Using AI Agents Because Nobody Has Written the Program*](essays/nobody-has-written-the-program.md):
frameworks as the intermediate representation, the company model as program state, Theory of
Constraints as the scheduler, agents as the runtime — legibility before autonomy.

## What Instinct is

A visual operating system for making a company legible, identifying its current constraint, and
coordinating governed human-and-agent work against that constraint.

It is a **diagnostic tool that scales past its inventor**: designed so a trained salesperson in an
advisor network can run the full diagnostic and produce the outputs on their own. The expertise —
what best-in-class looks like per vertical, which questions expose the gaps, what a gap implies
about the constraint — is encoded in the product, not resident in the operator. That single
requirement drives most of the design: pre-loaded BIC templates, guided sessions, pre-generated
call questions, computed (not vibes) constraint hypotheses.

## The loop

```mermaid
flowchart LR
    A[Evidence] --> B[Company Model]
    B --> C[Constraint]
    C --> D[Prescription]
    D --> E[Authority]
    E --> F[Work]
    F --> G[Outcome]
    G --> A
```

Evidence (research, calls, transcripts, systems) becomes a structured **Company Model**. The model
plus best-in-class benchmarks surfaces the **Constraint**. The constraint gets a **Prescription**
— of which a governed agent is one intervention type, not the only one. Every intervention passes
through **Authority** (a named human owner, explicit scopes, signed approval) before **Work**
happens, and every **Outcome** flows back into the model. The loop never closes for good: the
weekly operating review re-runs it, which is why the model stays alive instead of decaying into a
polished archive.

## The category

Forward-deployed strategy, in the Palantir / 8090 mold — where the durable business is not the
intelligence but the *harness around it*: ontology, lineage, governance, auditability.

- **Palantir's** product is the ontology; forward-deployed engineers populate it.
- **8090's** pitch: AI can already do the work; the hard part is governance and keeping systems
  coherent while dozens of agents modify them.
- **Instinct's** version: the ontology is the consulting-framework library rendered as a living
  model, and the Diagnostic is the forward-deployment — it populates the ontology *while the
  client watches*, in the sales call itself.

## What Instinct is not

- Not a chatbot, a document repository, or a dashboard about the past
- Not an agent marketplace, and not automation-first consulting — agents are prescribed against a
  constraint or not at all
- Not an agent runtime — it produces governed manifests and meets clients on the runtime they
  already use ([ADR-0003](adr/0003-runtime-agnostic-agent-manifests.md))
- Not a static digital twin — a model without the maintenance loop is a decaying artifact, and the
  maintenance loop is the retainer

## The end state

A client company where: the operating model is current and owned; the constraint is visible on one
screen with the throughput number it explains; every agent traces to a human authority, a rule,
and a signed approval; and a resident **Strategist** runs the framework library against live
initiatives — the forward-deployed strategy layer, disseminating decisions down the org chart as
tasks. The advisor's weekly operating review keeps all of it honest.

Where this goes as a business — channel, moat, exit — is [05-business.md](05-business.md).
