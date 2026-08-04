# 06 - Instinct Product Blueprint

## Purpose

This document translates the Instinct thesis into a coherent product architecture. It removes the historical boundaries between separate prototypes and reorganizes them as one platform.

The central design rule is simple:

> The user sees one Instinct workspace. The platform may contain many services, but the product should not expose the history of how those services were created.

## Product definition

Instinct is a visual operating system for making a company legible, identifying its current constraint, and coordinating governed human-and-agent work against that constraint.

It serves two related users:

- **Advisor:** facilitates discovery, diagnosis, mapping, and intervention design.
- **Client operator:** maintains the company model, reviews priorities, approves actions, and works with agents.

These users share the same company model but need different default views and permissions.

## Product hierarchy

### Platform

**Instinct**

The single customer-facing product and app shell.

### Customer-facing product areas

1. **Home**
2. **Diagnostic**
3. **Company Model**
4. **People**
5. **Systems**
6. **Priorities**
7. **Agents**
8. **Workrooms**
9. **Governance**
10. **Memory**

### Underlying platform services

| Service | Responsibility | Historical source |
|---|---|---|
| Research service | Public research, source capture, competitor and market signals | Tier4flywheel research |
| Session service | Guided calls, live capture, transcripts, scores | Call Module |
| Model service | Canonical company entities, facts, relationships, decisions | Company Brain / Super BMC |
| Framework service | Framework contracts, workflows, variables, artifacts | Atlas / Offer OS / skill index |
| Organization service | People, roles, responsibilities, tasks, ownership | Pedigree |
| Capability service | Systems, integrations, tools, APIs, scopes | System Catalog |
| Agent service | Agent definitions, personas, manifests, execution state | Personasmith / Soulwright |
| Governance service | Authority, rules, approval gates, attestations, evidence | Signet / Notary |
| Collaboration service | Human-and-agent rooms, outputs, decisions, open items | Buzz Roundtable |
| Maintenance service | Intake, conflict detection, staleness, review queues | Fireflies intake / Brain maintenance |

Historical project names should be retained only in migration notes and repository references.

## Core product loop

```mermaid
flowchart LR
    A[Observe] --> B[Understand]
    B --> C[Prioritize]
    C --> D[Design intervention]
    D --> E[Authorize]
    E --> F[Execute]
    F --> G[Learn]
    G --> A
```

### Observe

Collect evidence from research, conversations, files, systems, and operating activity.

### Understand

Structure evidence into the company model using business, organization, and system views.

### Prioritize

Identify the governing constraint, associated gaps, and current priorities.

### Design intervention

Choose a process change, initiative, workflow, role clarification, system change, or agent.

### Authorize

Confirm accountable owner, allowed capabilities, approval gates, and evidence requirements.

### Execute

Run work in a human-and-agent workroom.

### Learn

Capture outcomes, decisions, conflicts, and new evidence back into the model.

## Navigation architecture

### Global navigation

- Workspace switcher
- Search and command bar
- Current constraint indicator
- Review queue indicator
- Notifications and approvals
- User and role menu

### Workspace navigation

#### Home

The executive operating view.

Key modules:

- Current constraint
- Throughput measure
- Top three priorities
- Open approvals
- Material changes since last review
- Stale or conflicting knowledge
- Active workrooms
- Recommended next action

#### Diagnostic

The advisor-led entry point.

Subsections:

- Engagement setup
- Pre-call research
- Live session
- Benchmark comparison
- Gap scores
- Constraint hypothesis
- Report and follow-up

#### Company Model

The business model and strategy layer.

Subsections:

- Business model
- Value chain
- Customers
- Offers
- Channels
- Economics
- Market and competitors
- Assumptions
- Framework library

#### People

The responsibility and authority layer.

Subsections:

- Org map
- Roles
- Responsibilities
- Tasks
- Domain owners
- Decision rights
- Capacity and strain

#### Systems

The capability layer.

Subsections:

- Application catalog
- Integrations
- Data sources
- APIs and MCP servers
- Capabilities
- Access scopes
- System owners
- Coverage and gaps

#### Priorities

The improvement layer.

Subsections:

- Current constraint
- Gap analysis
- Initiative portfolio
- Decision log
- Measures
- Experiments
- Weekly review

#### Agents

The governed agent catalog.

Subsections:

- Recommendations
- Draft manifests
- Active agents
- Agent owners
- Tools and scopes
- Evaluation
- Change history
- Retired agents

#### Workrooms

The execution surface.

Subsections:

- Active rooms
- Team and agent roster
- Objective and success measure
- Open items
- Files and artifacts
- Decisions
- Summary and handoff

#### Governance

The trust and control layer.

Subsections:

- Approval inbox
- Authority map
- Rule packs
- Exceptions
- Attestations
- Evidence packets
- Access reviews
- Audit history

#### Memory

The truth-maintenance layer.

Subsections:

- Sources
- Facts
- Decisions
- Intake queue
- Conflicts
- Stale records
- Sensitivity
- Domain ownership
- Change ledger

## Primary user journeys

### Journey 1: Advisor diagnostic

1. Advisor creates a company workspace.
2. Advisor enters company, URL, contact, and diagnostic type.
3. Instinct generates a sourced pre-call brief.
4. Advisor reviews low-confidence claims and suggested questions.
5. Advisor launches the visual session.
6. Each framework section displays best-in-class, known evidence, and current delta.
7. Client statements confirm, reject, or amend evidence.
8. Advisor scores each section and flags constraint signals.
9. Instinct presents the lowest-scoring, highest-throughput gaps.
10. Advisor and client confirm a constraint hypothesis.
11. Instinct creates the initial company model, report, decisions, and next-step proposal.

### Journey 2: Full company mapping

1. Client accepts a mapping engagement.
2. Instinct displays model completeness by domain.
3. Advisor launches structured sessions for value chain, organization, and systems.
4. People are assigned responsibilities and domain ownership.
5. Tasks are linked to systems and capabilities.
6. Decision rights and approval requirements are captured.
7. Sources and facts are reviewed for trust and freshness.
8. Instinct calculates legibility and memory-readiness gaps.
9. Advisor and client approve the target operating model.

### Journey 3: Agent prescription and issuance

1. A priority or task is marked as a candidate for agent support.
2. Instinct shows why the task is suitable or unsuitable.
3. A draft manifest is generated from the task, company context, systems, and authority model.
4. The human owner reviews purpose, tools, scopes, and prohibited actions.
5. Required approvers modify and sign the manifest.
6. The agent is issued to a workroom.
7. Actions requiring approval route to the appropriate human.
8. Performance, exceptions, and evidence are recorded.

### Journey 4: Weekly operating review

1. Instinct summarizes changes since the last review.
2. The team reviews the current throughput measure.
3. The constraint is confirmed, refined, or replaced.
4. Active initiatives report progress and blockers.
5. New decisions and assumptions are recorded.
6. Stale or conflicting facts are resolved.
7. Agent performance and exceptions are reviewed.
8. Priorities and next actions are updated.

## Domain model

### Stable foundation objects

These should exist early because nearly every experience depends on them:

- Company
- Person
- Role
- Team
- Fact
- Source
- Relationship
- Decision
- Domain
- Owner
- Framework
- Framework variable
- Artifact

### Operating objects

Add as the prototype moves beyond diagnosis:

- Responsibility
- Task
- Process
- System
- Capability
- Constraint
- Measure
- Initiative
- Experiment
- Workroom

### Governance objects

Add only when the approval experience is being tested:

- Authority grant
- Rule
- Scope
- Agent manifest
- Approval request
- Attestation
- Exception
- Evidence packet

## Data design principles

1. Records are append-only where history matters.
2. Current state is a view derived from events and lifecycle status.
3. Every material record has provenance.
4. Every material domain has a human owner.
5. Relationships are first-class, not hidden in text.
6. Frameworks read and write typed variables.
7. Artifacts point back to the records that generated them.
8. Inferred records remain visibly distinct from verified records.
9. Sensitive data is labeled and enforced.
10. Every volatile record has a review date.

## Advisor mode and operator mode

### Advisor mode

Optimized for:

- engagement pipeline
- research review
- facilitation
- benchmark comparison
- coverage gaps
- report generation
- proposal and intervention design

### Operator mode

Optimized for:

- current constraint
- priorities
- workrooms
- decisions
- approvals
- agent oversight
- knowledge maintenance

The same screen can support both modes through defaults and permissions, but the product must not force operators to navigate an advisor's engagement workflow every day.

## MVP boundary

The first integrated product should prove one complete loop, not every service.

### In scope

- Company workspace
- Seeded pre-call research
- One diagnostic type
- One complete best-in-class template
- Live visual framework session
- Fact verification and rejection
- Gap scoring
- Constraint confirmation
- Company overview
- Basic company model
- Priority page
- Draft agent recommendation
- Manifest approval simulation
- Workroom simulation
- Weekly review summary

### Simulated with seed data

- public research
- transcript parsing
- system connections
- agent execution
- approval signatures
- activity events
- maintenance alerts

### Out of scope

- production-grade ontology
- generalized framework authoring
- real-time multi-agent orchestration
- broad connector library
- cryptographic attestation infrastructure
- enterprise identity reconciliation
- autonomous cross-system actions
- full billing and advisor marketplace

## Success criteria for the visual prototype

A person unfamiliar with Instinct should be able to use the prototype and answer these questions without explanation:

1. What problem does Instinct solve?
2. What enters the system first?
3. What is the company model?
4. How does the system identify what matters?
5. Why is an agent recommended?
6. Who controls what the agent can do?
7. Where does work happen?
8. How does the system learn and stay current?
9. What would the client pay for initially?
10. Why would the client continue paying?

## Product decisions that should remain fixed during prototype work

- Instinct is the only top-level product name.
- The company model is the center of gravity.
- The current constraint is visible throughout the product.
- The visual diagnostic is the primary entry point.
- Frameworks are views and workflows, not separate products.
- People and systems are modeled before sensitive agent execution.
- Governance is connected to actual authority and capabilities.
- Every intervention closes the loop by updating the model.

## Open questions to test visually

- Should the primary metaphor be a map, operating room, cockpit, or workspace?
- Does the user understand the difference between Company Model and Memory?
- Should Priorities be its own area or the center of Home?
- Are Workrooms necessary in the initial demo, or can one initiative room prove the concept?
- Is a single current constraint too rigid for complex enterprises, or should the model support one constraint per operating system?
- How much of the benchmark should the client see during a live call?
- Which actions feel important enough to require a visible signature?
