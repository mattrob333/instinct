# 06 - Instinct Roadmap

## Roadmap principle

Build proof in layers. Do not build infrastructure simply because the final architecture will
eventually need it ([ADR-0007](adr/0007-prototype-before-infrastructure.md)).

Each phase must reduce a specific product risk and produce an artifact that can be tested with real users.

## Phase 0: Align the thesis — **substantially complete**

### Goal

Make the product understandable to the team and to a newcomer.

### Deliverables

- ✅ vision + mental model ([01-vision](01-vision.md))
- ✅ canonical system flow ([02-system-flow](02-system-flow.md))
- ✅ product architecture ([03-architecture](03-architecture.md))
- ✅ naming settled ([ADR-0001](adr/0001-instinct-sole-product-name.md), [CONTEXT.md](../CONTEXT.md))
- ✅ historical repos mapped with a harvest plan ([source-repos](source-repos.md))
- ✅ visual prototype plan ([specs/prototype-plan](specs/prototype-plan.md))
- ⬜ agreed golden-path narrative (the demo company — see "The next decision" below)

### Exit criteria

- ✅ the team can explain Instinct in one consistent way
- ✅ the historical projects have an agreed place in the new architecture
- ✅ Instinct is confirmed as the sole top-level product name
- ⬜ the first user journey is fixed (blocked on the demo-company choice)

## Phase 1: Clickable visual prototype

### Goal

Validate the mental model and user experience without production backend work.

### Build

- app shell
- executive home
- pre-call research brief
- visual diagnostic workspace
- gap and constraint reveal
- company-model update view
- priority and intervention page
- agent manifest
- governance approval
- workroom
- weekly operating review

### Data

- one coherent fictional company
- deterministic seed data
- simulated events and state transitions

### Testing

- 5 to 10 people unfamiliar with the product
- 3 to 5 advisors
- 3 to 5 executives or operators

### Exit criteria

- users can explain the full product loop
- users distinguish evidence, model, constraint, and intervention
- advisors can facilitate the diagnostic from the interface
- recurring value is visible
- the required data objects are clear

## Phase 2: Advisor diagnostic pilot

### Goal

Prove the wedge with real client sessions.

### Build

- workspace creation
- engagement setup
- one real research pipeline
- one best-in-class template
- live fact capture
- value-chain capture in the session
- leadership-level org capture (the org audit is mandatory in every engagement — [ADR-0002](adr/0002-org-audit-mandatory.md))
- verification and rejection
- section scoring
- constraint decision record
- report generation
- basic export

### Deliberate limits

- one vertical
- one diagnostic type
- one advisor workflow
- no generalized framework builder
- no production agent execution

### Pilot target

Run at least three real diagnostics in the same vertical.

### Measures

- preparation time
- session completion rate
- client perceived value
- percentage of research claims confirmed or rejected
- time to constraint agreement
- conversion to mapping engagement
- repeated questions or missing data

### Exit criteria

- the diagnostic creates a useful constraint hypothesis
- clients understand the benchmark and evidence
- the session creates reusable company records
- at least one client pays for deeper mapping

## Phase 3: Company mapping workspace

### Goal

Prove that the diagnostic can expand into a maintained company model.

### Build

- company-model foundation
- facts, sources, entities, relationships, decisions
- value-chain view
- people and responsibility mapping
- system catalog
- domain ownership
- model completeness
- memory-readiness assessment
- review queues

### Measures

- time to create a useful model
- model coverage by domain
- number of decisions linked to evidence
- number of responsibilities with named owners
- number of tasks linked to systems
- user trust in current-state records

### Exit criteria

- the model supports at least one real operating decision
- the client uses the workspace between facilitated sessions
- the team can identify the minimum production schema
- knowledge maintenance is not entirely manual

## Phase 4: Intervention and workflow engine

### Goal

Connect the model to repeatable improvement work. This is where frameworks graduate from
classification vocabulary to executed programs — BMC first
([ADR-0016](adr/0016-frameworks-shown-vs-run.md)).

### Build

- framework contracts
- typed workflow inputs and outputs
- artifact plus variables pattern
- constraint-to-intervention recommendations
- initiative pages
- measures and experiments
- weekly operating review

### Measures

- reuse of prior company context
- reduction in repeated discovery
- quality of intervention recommendations
- percentage of workflow outputs reused downstream
- evidence that the selected constraint moved

### Exit criteria

- at least two workflows read and write shared company-model variables
- the company model improves the quality of the second workflow
- clients use the weekly review to update priorities

## Phase 5: Governed agent issuance

### Goal

Prove the authority-to-agent chain before broad execution.

### Build

- responsibilities and tasks
- capabilities and scopes
- authority grants
- draft agent manifests
- approval gates
- attestations, hash-bound, with staleness invalidation ([ADR-0009](adr/0009-adopt-waveforge-patterns.md))
- evidence packets
- agent lifecycle states
- the first runtime export adapter — manifests are runtime-agnostic and deploy to the client's existing stack ([ADR-0003](adr/0003-runtime-agnostic-agent-manifests.md))
- simulated or tightly bounded execution

### Deliberate limits

- start with low-risk tasks
- use a small connector set
- require explicit human ownership
- avoid autonomous cross-system execution

### Measures

- time to review and issue a manifest
- percentage of requested scopes removed or modified
- approval turnaround
- exceptions and blocked actions
- usefulness of evidence packets
- owner confidence

### Exit criteria

- an agent can be traced from business priority to task, owner, tools, scopes, and approval
- approvers understand what they are authorizing
- the system can show why an action was allowed or blocked

## Phase 6: Human-and-agent workrooms

### Goal

Prove that governed agents can participate in normal operating work while preserving decisions and context.

### Build

- workroom objectives
- human and agent roster
- shared context
- artifacts
- open items
- decisions
- tool activity
- approval requests
- summary and handoff
- model update flow

### Measures

- work completed per room
- human intervention rate
- decision capture rate
- artifact reuse
- context flowing back into the model
- user preference versus existing collaboration tools

### Exit criteria

- workrooms produce measurable outcomes
- material decisions reliably update the model
- users understand the agent's role and limits
- the collaboration surface is more valuable than a generic chat interface

## Phase 7: Maintained operating system

### Goal

Prove recurring value and durable retention.

### Build

- meeting and document intake
- change detection
- conflict resolution
- staleness policies
- owner review queues
- agent evaluation
- constraint history
- operating review cadence
- customer export and portability

### Measures

- monthly active operators
- review queue completion
- stale-record rate
- decision and model update frequency
- time saved in recurring reviews
- agent value delivered
- retention and expansion

### Exit criteria

- customers rely on the model for recurring operating decisions
- the model stays trusted over time
- the maintenance loop supports a viable recurring price
- clients expand workflows, teams, or governed agents

## Cross-phase architecture rules

1. Keep one company-model contract.
2. Do not create separate truths for separate modules.
3. Keep provenance and lifecycle from the first pilot.
4. Use adapters so seed data can later be replaced by services.
5. Add objects only when a validated workflow needs them.
6. Preserve exportability.
7. Treat governance as a chain from authority to real capability.
8. Instrument every phase for learning.

## Immediate 30-day focus

### Week 1

- finalize the golden-path narrative
- select the demo-company profile
- create the seed-data outline
- sketch the 11 golden-path scenes

### Week 2

- build app shell and executive home
- build research brief
- build visual diagnostic workspace

### Week 3

- build constraint reveal and company-model update
- build priority and agent recommendation
- build manifest and approval flow

### Week 4

- build workroom and weekly review
- connect state transitions
- run first unfamiliar-user tests
- revise language and navigation

## What not to do yet

- rename every repository
- merge all codebases
- build a universal ontology
- support many verticals
- create a public agent marketplace
- add dozens of integrations
- implement cryptographic governance before testing approval comprehension
- optimize for autonomous execution
- build a complex graph visualization before validating the core journey

## The next decision

The highest-leverage next decision is the demo company and its constraint narrative. That single choice determines the seed data, screens, diagnostic template, agent recommendation, approval story, and weekly-review outcome.
