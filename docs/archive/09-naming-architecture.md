# 09 - Instinct Naming Architecture

## Recommendation

Use **Instinct** as the only top-level customer-facing product name.

Do not rush to create branded names for every module. The existing names were useful while the ideas were separate, but preserving all of them would force users to learn the history of the build instead of understanding the product.

## Naming principles

1. **Name the platform once.** Instinct is the product.
2. **Use plain-language module names.** A user should understand navigation without a glossary.
3. **Reserve distinctive names for true standalone assets.** A name earns permanence only when it has its own buyer, community, protocol, or defensible identity.
4. **Separate customer language from internal services.** Engineering can use service names that never appear in the interface.
5. **Name around the user's job, not the implementation.** Prefer Diagnostic over Call Module and Governance over Notary Console.
6. **Avoid stacking metaphors.** Brain, atlas, pedigree, signet, forge, soul, and buzz each imply a different world.
7. **Delay irreversible branding.** Validate the architecture and workflows before naming sub-products.

## Proposed customer-facing vocabulary

| Product concept | Recommended label | Meaning |
|---|---|---|
| Overall platform | **Instinct** | The complete living operating model and improvement system |
| Executive landing page | **Home** | Current constraint, priorities, changes, and actions |
| Call Module / audit flow | **Diagnostic** | Research, guided session, benchmark, and gap analysis |
| Company Brain | **Company Model** | Structured representation of how the company works |
| Knowledge maintenance | **Memory** | Sources, facts, conflicts, freshness, and review queues |
| Super BMC / frameworks | **Frameworks** | Business views and guided analytical workflows |
| Pedigree | **People** | Organization, responsibilities, tasks, and ownership |
| System Catalog | **Systems** | Applications, integrations, capabilities, and scopes |
| Constraint and initiative layer | **Priorities** | Constraint, measures, decisions, and interventions |
| Personasmith and manifests | **Agents** | Recommended, draft, active, and retired governed agents |
| Buzz collaboration layer | **Workrooms** | Human-and-agent execution spaces |
| Signet / Notary | **Governance** | Authority, rules, approvals, attestations, and evidence |

## Recommended navigation

- Home
- Diagnostic
- Company Model
- People
- Systems
- Priorities
- Agents
- Workrooms
- Governance
- Memory

This vocabulary is deliberately boring in the best way. It reduces cognitive load and lets the product experience carry the differentiation.

## Internal service naming

Engineering and architecture documents may use stable service names:

- research-service
- session-service
- model-service
- framework-service
- organization-service
- capability-service
- agent-service
- governance-service
- collaboration-service
- maintenance-service

These names describe boundaries without creating extra brands.

## Treatment of existing names

### Retire from customer-facing use

- Advisor OS
- CompanyOS
- Tier4flywheel
- Super BMC
- Atlas
- MiniPedigree
- Personasmith
- Soulwright
- Homeslice
- Buzz Roundtable
- Offer OS

These can remain as repository names, prototype codenames, migration references, or internal libraries.

### Consider preserving

#### Signet

Signet is the strongest candidate for a lasting sub-brand because it can plausibly become a distinct governance protocol, attestation layer, or standalone enterprise product.

Recommended treatment now:

- Interface label: **Governance**
- Internal or protocol label: **Signet**
- Possible future product: **Signet by Instinct**

Do not expose both Governance and Signet as separate modules unless they truly become separate products.

#### Instinct

Instinct works well as the umbrella because it suggests judgment, pattern recognition, and action without locking the product into AI, consulting, or knowledge management.

Before major investment, complete normal trademark and domain diligence.

## Language system

Use the following terms consistently in product and sales material.

### Preferred terms

- company model
- current constraint
- evidence
- source
- fact
- decision
- responsibility
- capability
- intervention
- agent manifest
- approval gate
- attestation
- workroom
- review queue
- best-in-class pattern
- business legibility
- governed execution

### Terms to use carefully

#### Company Brain

Useful as an explanatory metaphor, but weaker as the primary product noun. It can imply a document repository or chatbot memory. Prefer **Company Model** in the interface and use “living company brain” in narrative copy.

#### Digital twin

Avoid as the main category. It often implies physical systems, simulation, or exhaustive real-time representation. Instinct is intentionally selective and decision-oriented.

#### Autonomous agent

Avoid unless autonomy is specifically bounded and evidenced. Prefer **governed agent**.

#### Automation

Use as one intervention type, not the value proposition.

#### Ontology

Use in technical and investor contexts. Prefer **company model** with customers.

## Suggested one-line descriptions

### Primary

**Instinct is a living operating model that helps companies identify what matters and coordinate governed human-and-AI work around it.**

### More concrete

**Instinct maps how a company works, finds its current constraint, and gives people and AI the context and authority to improve it safely.**

### Advisor-led motion

**Instinct turns strategic discovery into a maintained company model and a governed execution plan.**

### Category-led

**Instinct is the business-legibility platform for governed AI operations.**

## Suggested hierarchy for external communication

### Brand

Instinct

### Category

Business Legibility Platform

### Product promise

Understand the company. Identify the constraint. Govern the work.

### Three-part story

1. **See clearly** - create a sourced, visual model of the business.
2. **Choose intelligently** - identify the constraint and prioritize the right intervention.
3. **Act safely** - coordinate humans and governed agents with explicit authority.

## Naming decision rules going forward

A new branded name should be rejected unless at least two of these are true:

- it has a distinct buyer
- it has a distinct pricing model
- it has a distinct distribution channel
- it can operate independently
- it has a defensible protocol or standard
- customers repeatedly refer to it as a separate thing

Everything else should remain a feature, view, workflow, template, or internal service inside Instinct.
