# Nobody Is Using AI Agents Because Nobody Has Written the Program

> **Framing essay** — Matt Roberson, August 2026. Written outside the repo, kept verbatim as
> the narrative companion to [01-vision](../01-vision.md): the compiler metaphor that explains
> what Instinct is to someone who has never seen it. The essay uses public-facing prose;
> the vocabulary map to repo canon is at the bottom. Sequel: [*The Compiler
> Arrives*](the-compiler-arrives.md) — the full framework stack as one running system.

There is a question going around right now that deserves a real answer. For all the money,
models, and hype, why isn't the general public using AI agents? Your friends and family stare
at their phones all day and get paid to work in browser tabs, and yet almost none of them touch
an agent. ChatGPT and Claude are wildly popular, but look at the engagement data and most
people are using them like a glorified Google plus Grammarly. The tech is ready. The moment
hasn't come.

One popular theory blames passivity. Today's agents sit idle until a human shows up with a
prompt, so the fix must be to flip the relationship and build agents that act first, always on
and self-directed, coming to you with finished work instead of waiting to be asked. In that
view, autonomy is the unlock.

I think that theory is close, but it treats the symptom. An agent that initiates without a
model of your world is not an assistant. It is a spam bot with your credentials. The reason
nobody uses agents is not that agents lack initiative. It is that there is nothing legible for
them to act on. Your life and your business are tribal knowledge, scattered tabs, and
undocumented process. Autonomy is a runtime feature. Legibility is the prerequisite.

That prerequisite is what I have been building toward, and working on it has led me somewhere
I did not expect. I think we are watching a new kind of programming language emerge. A hybrid
language, written jointly by humans and AI, where the syntax is business frameworks and the
runtime is agents. That sounds abstract, so let me make it concrete, because the analogy maps
almost component for component.

## The frameworks are the intermediate representation

In compilers, humans write high-level code, machines execute low-level instructions, and the
intermediate representation in between is the layer both toolchains can operate on.

Business frameworks are exactly that layer. The Business Model Canvas, Porter's Five Forces,
value chain analysis, Theory of Constraints. Humans have more than fifty years of literacy in
these tools. Every MBA, every operator, every board member can read them. And the models have
absorbed thousands of McKinsey decks, HBS cases, and books written in them. These frameworks
are the one layer where human strategic intent and AI reasoning are mutually intelligible
without translation loss.

That is not a metaphor. It is why starting with a Business Model Canvas intake works at all.
When you run a founder through the canvas and ask the deep questions, you are not filling out
a worksheet. You are breaking the business down into first principles: who the customer
actually is, what value is actually delivered, how it flows, what it costs, what constrains
it. The frameworks are how those first principles get expressed in a representation that both
the human team and the AI can operate on natively. Strip the business to its atoms, then write
those atoms in the shared language.

## The company brain is program state

Every program needs memory. In this language, memory is the company brain: a structured
knowledge base with one canonical home for every durable fact, source links for verification,
lifecycle labels that separate current truth from old experiments, and write boundaries so one
function's agent cannot silently rewrite another function's rules.

That is not documentation. Documentation is something you write once and let rot. This is
state the program reads and writes. Every discovery call, every weekly meeting transcript,
every decision flows in, gets reviewed, and updates the canonical record. The agents act on
it, and their results update it in turn.

## Theory of Constraints is the scheduler

This is the part almost nobody has, and it is the part that makes everything else work. A
language needs control flow. Something has to decide what executes next.

Theory of Constraints gives you that deterministically. Find the constraint. Subordinate
everything else to it. Elevate it. When it breaks, find the next one and repeat. Run a
business through this scheduler and you do not get a pile of parallel recommendations, which
is what most AI strategy output looks like today. You get a sequence. This first, because it
unblocks that, which unblocks the next thing. Sequenced execution is the difference between a
strategy deck and a program.

## KPIs are the test suite, and the loop is the control structure

Here is the whole system in one line of pseudocode:

```
while (throughput < target) { run agents; measure; re-diagnose }
```

Give the system a goal worth aspiring to. My favorite version: pick a benchmark company, the
best-in-class operator one level above you in your sector, and make closing the gap to them
the assertion the entire program is trying to pass. Reconstruct how they actually operate from
public evidence, redesign each function of your business to that standard, and loop agents
against your KPIs until the numbers pass.

Goal, context, loop, exit condition. That is a programming language, not a chat session.

## Agents are just the runtime

And this is what reframes the whole debate. Everyone is arguing about the runtime. Should
agents initiate? Should they be autonomous? Should they run 24/7? Meanwhile, nobody has
written the program. An idle runtime is not a product failure. It is a missing program.

Prompting was assembly language: powerful, unforgiving, and accessible to almost no one. This
framework layer is the high-level language. And the people who can write in it, who can take a
real business, express it in the intermediate representation, wire up the state, the
scheduler, and the loops, are the new class of developer.

Except the job title already exists. It is called a consultant. The McKinsey playbook was
always pseudocode waiting for a compiler.

## Why the agent moment arrives through business first

This also answers the original puzzle cleanly. The agent moment is not arriving consumer-first
like Instagram or Uber because consumers have no ontology of their lives and will never sit
through building one. Businesses are different. Businesses can be made legible. Someone just
has to do the legibility work: the intake, the canvas, the constraint diagnosis, the company
brain.

So the crossover comes to business first, through exactly this kind of system. Consumers get
their moment later, when their ontology arrives for free through calendars, inboxes, and
purchase history instead of through an onboarding interview.

One honest caveat, because the compiler analogy has a weak point: determinism. Real programs
execute the same way twice. This runtime is stochastic agents acting on a market that fights
back. That does not break the model. It just means the language is closer to a control system
than a compiler. The loop is not "run until output matches spec." It is measure, re-diagnose,
re-plan. Which, conveniently, is exactly what Theory of Constraints already is. The feedback
loop is not plumbing. It is the thing that makes the language real.

We do not bring AI to your business. We bring your business to AI. And once your business is
written in a language AI can execute, the agents finally have a program to run.

---

## How the essay maps to repo canon

The essay is public prose; the repo speaks [CONTEXT.md](../../CONTEXT.md). The mapping,
component for component:

| Essay term | Repo canon | Where it lives |
|---|---|---|
| The intermediate representation (frameworks) | BMC + value chain + BIC Templates; **Framework** as a first-class object | Diagnostic Session; [Framework Runs](../specs/backend-pipelines.md) — one harness, typed variables in/out |
| The company brain (program state) | **Company Model + Memory** (the split that retired "company brain") | [ADR-0006](../adr/0006-model-memory-split.md); one write path `assert()` with provenance ([backend](../07-backend.md)) |
| "One canonical home… source links… lifecycle labels" | Fact Record: claim + source + confidence + lifecycle, append-only | [Company model spec](../specs/company-model.md) |
| "Write boundaries so one function's agent cannot silently rewrite another's rules" | Scopes + notary rulings + rule packs + RLS | [ADR-0011](../adr/0011-notary-authority-is-client-side.md), [runtime spec](../specs/backend-agent-runtime.md) |
| ToC as scheduler | The constraint queue: NOW → NEXT, retiring promotes rank+1 | Priorities surface; Gap service |
| Benchmark company / "the assertion the program is trying to pass" | **BIC Template** — the per-vertical top-decile profile with delta scoring | Diagnostic; the demo's Meridian Coffee |
| The loop (`while throughput < target`) | **Weekly Operating Review** — measure, re-diagnose, publish one revision | [ADR-0009](../adr/0009-adopt-waveforge-patterns.md) staleness; review-publish transaction |
| Agents as runtime | Runtime-agnostic **Agent Manifests**, deployed via adapters | [ADR-0003](../adr/0003-runtime-agnostic-agent-manifests.md) |
| "Spam bot with your credentials" (the failure mode) | The governance answer: an agent is a delegation of somebody's authority | Agent Builder / Signet; the Wesco positioning |
| The legibility work | The Diagnostic + mandatory Org Audit — no audit, no self-serve agents | [ADR-0002](../adr/0002-org-audit-mandatory.md), ADR-0011 |
| Consultants as the new developers | The advisor channel; salesperson-runnable constraint | [05-business](../05-business.md) |
| Control system, not compiler | Staleness invalidation, conflict records, refresh diffs — the model fights entropy | Memory layer; [data-model spec](../specs/backend-data-model.md) |
