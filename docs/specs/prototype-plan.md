# Spec — Visual Prototype Plan (Phase 1)

> The active Phase-1 artifact per the [Roadmap](../06-roadmap.md) and
> [ADR-0007](../adr/0007-prototype-before-infrastructure.md). Prototype scope must also reflect
> the newer decisions: org capture in the session ([ADR-0002](../adr/0002-org-audit-mandatory.md))
> and a manifest-export moment in the agent story ([ADR-0003](../adr/0003-runtime-agnostic-agent-manifests.md)).

## Objective

Build a high-fidelity, clickable Instinct prototype that proves the product story before the production backend exists.

The prototype is not a collection of isolated screens. It should demonstrate one complete customer journey with realistic seed data and visible state changes.

## Prototype thesis

The key product bet is that a user can understand a complex company more quickly when the interface combines:

- a visual business map
- sourced evidence
- best-in-class comparison
- a clearly stated constraint
- connected people and systems
- a governed path from decision to execution

The prototype should test that bet.

## Demo company

Use one fictional but believable mid-market company with enough complexity to demonstrate all layers.

Recommended profile:

- service or field-operations company
- $10M to $50M revenue
- multiple locations
- 75 to 250 employees
- recurring and project revenue
- fragmented technology stack
- owner or executive bottleneck
- visible sales-to-operations handoff problem

The company should have:

- a public website
- leadership team
- product or service offers
- customer segments
- competitors
- a basic org chart
- 8 to 12 software systems
- sample meetings and decisions
- one clear throughput constraint

All seed data should support the same coherent narrative.

## Golden-path story

The demo should take 12 to 18 minutes and follow this sequence.

### Scene 1: Executive home

The user lands on a company overview.

Show:

- current constraint
- throughput measure
- top priorities
- current company-model coverage
- recent material changes
- pending approvals
- memory health

Primary action: **Run diagnostic**

### Scene 2: Engagement setup

The advisor enters or reviews:

- company
- website
- contact
- diagnostic type
- business type
- session date

The screen explains what the session will produce.

Primary action: **Generate pre-call brief**

### Scene 3: Research brief

Display a sourced pre-call view with:

- company identity
- offer surface
- customers
- competitors
- market forces
- people
- technology signals
- strain signals
- suggested questions

Each claim shows:

- source
- confidence
- unverified status
- mapped company-model area

Primary action: **Prepare session**

### Scene 4: Live diagnostic workspace

This is the signature screen.

Use a large visual framework canvas. One section is active at a time.

The active section shows three lanes:

1. **Best-in-class**
2. **Current evidence**
3. **Delta and notes**

Actions:

- confirm a claim
- reject a claim
- edit a claim
- add a new fact
- record a quote
- score the section
- flag a constraint signal
- move to the next section

The interface should visibly accumulate knowledge as the call progresses.

### Scene 5: Gap and constraint reveal

Display:

- section scores
- material gaps
- supporting evidence
- throughput links
- likely constraint
- alternative hypotheses

The advisor and client confirm the current constraint.

Primary action: **Record decision**

### Scene 6: Company model update

Show how the session changed the model.

Views:

- facts confirmed
- facts rejected
- entities created
- relationships added
- assumptions remaining
- areas still incomplete

This scene proves that the diagnostic created durable infrastructure rather than only a report.

### Scene 7: Priority and intervention

Open the new constraint page.

Show:

- constraint statement
- evidence
- measure
- owner
- affected business-model areas
- affected responsibilities
- affected systems
- recommended interventions

Recommendations should include multiple intervention types, with an agent as only one option.

Primary action: **Review agent recommendation**

### Scene 8: Agent manifest

Display a proposed agent with:

- purpose
- user served
- responsibility supported
- tasks
- instructions
- tools
- data scopes
- approval gates
- prohibited actions
- success measures
- review date

The human owner can trim capabilities and request approval.

Primary action: **Send for approval**

### Scene 9: Governance approval

An approver sees:

- business reason
- requested capabilities
- relevant rule
- risk explanation
- proposed limitations
- evidence to retain

Actions:

- approve
- modify
- reject

The final action should feel deliberate and consequential, not like checking a generic box.

### Scene 10: Workroom

Show the human and approved agent working on the intervention.

Include:

- objective
- owner
- success measure
- agent roster
- messages
- tool activity
- approval request
- artifact
- decision
- unresolved item

Primary action: **Complete review**

### Scene 11: Weekly operating review

Return to the operating loop.

Show:

- throughput movement
- intervention progress
- decisions made
- new evidence
- model changes
- stale knowledge
- agent exceptions
- whether the constraint remains current

The demo ends by showing the executive home updated from Scene 1.

## Screen inventory

### Foundation screens

1. Workspace selector
2. Executive home
3. Global search and command palette
4. Notifications and approvals

### Diagnostic screens

5. Engagement setup
6. Pre-call brief
7. Session lobby
8. Live framework workspace
9. Gap analysis
10. Constraint confirmation
11. Report preview

### Model screens

12. Company-model overview
13. Business-model canvas
14. Value-chain map
15. Entity detail
16. Fact detail and provenance
17. Decision detail

### People and systems screens

18. Org and responsibility map
19. Person or role detail
20. System catalog
21. Capability and scope detail

### Priority and execution screens

22. Constraint detail
23. Initiative detail
24. Agent recommendation
25. Manifest editor
26. Approval detail
27. Workroom
28. Weekly operating review

### Maintenance screens

29. Intake queue
30. Conflict queue
31. Staleness queue
32. Change ledger

The prototype does not need every screen at full fidelity. The golden path screens should be complete. Supporting screens can be shallow but clickable.

## Epic map

### Epic 1: Workspace and company context

- select company
- display current context globally
- show company-model health
- maintain persistent constraint indicator

### Epic 2: Research and evidence

- display sourced research
- show confidence and lifecycle
- map claims to model areas
- review suggested questions

### Epic 3: Guided visual diagnostic

- navigate framework sections
- compare best-in-class with actual
- verify and reject evidence
- capture new facts
- score gaps
- identify constraint signals

### Epic 4: Living company model

- show entities, facts, and relationships
- display provenance
- distinguish current, unverified, rejected, and superseded records
- show model completeness

### Epic 5: Constraint and intervention

- explain why a constraint was selected
- connect the constraint to evidence, people, and systems
- compare intervention options
- assign owner and measure

### Epic 6: Governed agent issuance

- generate a manifest
- edit tools and scopes
- route approval
- record attestation
- show issued state

### Epic 7: Human-and-agent workroom

- define objective
- show roster and authority
- capture activity and artifacts
- request approval
- record decisions

### Epic 8: Continuous learning

- summarize outcomes
- update the model
- surface stale and conflicting records
- review whether the constraint moved

## Prototype state model

Use a deterministic seed-data store with event-like transitions.

Recommended top-level state:

```ts
interface PrototypeState {
  activeWorkspaceId: string;
  activeUserRole: "advisor" | "executive" | "operator" | "approver";
  engagement: Engagement;
  researchClaims: ResearchClaim[];
  session: DiagnosticSession;
  companyModel: CompanyModel;
  currentConstraint: Constraint;
  interventionOptions: Intervention[];
  agentManifest: AgentManifest;
  approval: ApprovalRequest;
  workroom: Workroom;
  weeklyReview: WeeklyReview;
}
```

Important transitions:

- research claim: unverified -> current or rejected
- session section: not_started -> active -> completed
- constraint: proposed -> confirmed
- intervention: recommended -> selected
- manifest: draft -> pending_approval -> approved -> issued
- workroom: planned -> active -> review
- fact: current -> stale or superseded

These transitions make the demo feel alive without requiring production services.

## Visual design direction

### Desired feeling

- strategic, not technical
- precise, not sterile
- high-trust, not futuristic theater
- visual and spatial, not form-heavy
- serious enough for enterprise use
- approachable enough for a facilitated client session

### Interface principles

1. Keep the current constraint visible.
2. Show provenance near the claim, not hidden in a modal.
3. Use maps and connected cards before large tables.
4. Make lifecycle visually obvious.
5. Separate observed evidence from interpretation.
6. Make human ownership visible wherever action appears.
7. Use progressive disclosure for governance detail.
8. Let users zoom from executive summary to source evidence.

### Reusable visual primitives

- evidence card
- fact chip
- lifecycle badge
- source marker
- entity card
- relationship edge
- framework cell
- gap meter
- constraint banner
- owner avatar and role
- capability badge
- approval gate
- attestation stamp
- activity event
- decision card
- freshness indicator

## Prototype implementation approach

### Recommended stack

- React or Next.js
- TypeScript
- component library with accessible primitives
- local JSON or TypeScript seed data
- client-side state machine or reducer
- Mermaid or a graph library for diagrams
- no production authentication required
- no production database required

### Build order

1. Establish design tokens and app shell.
2. Create the seed company and narrative.
3. Build executive home.
4. Build research brief.
5. Build live diagnostic workspace.
6. Build gap and constraint reveal.
7. Build company-model overview.
8. Build priority and agent recommendation.
9. Build manifest and approval flow.
10. Build workroom and weekly review.
11. Connect state transitions.
12. Test with people who have never heard the pitch.

## User-testing script

Ask the participant to narrate what they believe is happening.

Key prompts:

- What do you think this product does?
- What is the current problem at this company?
- Where did this claim come from?
- What changed during the diagnostic?
- Why is this intervention being recommended?
- What can the agent do?
- Who is responsible for it?
- What requires approval?
- How will the company know whether this worked?
- Why would this product remain useful next month?

Do not explain the product during the first pass. Confusion is data.

## Prototype exit criteria

Move into backend design only when:

- five unfamiliar users can explain the product loop accurately
- advisors can run the diagnostic without losing the conversation
- executives can identify the current constraint and evidence quickly
- users understand that the company model is more than a document library
- users understand why an agent is bounded by human authority
- the recurring value is visible without verbal explanation
- the team agrees on the minimum records required by the golden path

## Immediate next artifact

After this plan, create a clickable sitemap or low-fidelity wireframe for the 11 golden-path scenes. The artifact should show screen-to-screen transitions before visual polish begins.
