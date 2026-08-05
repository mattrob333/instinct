# Agent Audit Register — requirements spec

**Source:** Matt's checklist, 2026-08-05, written against the EU agent-governance obligations
that became applicable **August 2, 2026** (EU AI Act, [Reg. (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng);
[Article 50 transparency guidance](https://digital-strategy.ec.europa.eu/en/policies/guidelines-transparency-ai-generated-content);
[regulatory framework overview](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)).
Decision recorded in [ADR-0010](../adr/0010-evidence-packet-is-agent-audit-register.md).

**Shape:** one section for the organization, one **standardized record for every agent**.
Generated from the evidence ledger — never assembled by hand. A row the ledger cannot prove
renders as a gap, not an invented answer (ADR-0009).

**Who produces what:** Governance assembles the register from its ledger; **Organization**
supplies owners, overseers, and delegated authority (Matt: "the product Pedigree should
generate — a complete chain of accountability from human owner, to delegated authority, to agent
action, to approval, to evidence"); **Capability** supplies systems, scopes, and credential
state; Memory supplies freshness and review-queue state.

## The summary page (page one, mandatory)

Answers six questions:

1. What agents exist?
2. Who owns each one?
3. What can each one access and do?
4. Which agents can materially affect people or the business?
5. What evidence proves the controls actually operated?
6. Can every agent be immediately stopped and have its access revoked?

## 1 · Executive inventory

- Total number of agents
- Active, paused, retired and experimental agents
- Business departments using them
- High-risk, limited-risk and low-risk classifications
- Agents handling personal or sensitive data
- Agents capable of taking actions, not just generating recommendations
- Open incidents, control exceptions and overdue reviews

## 2 · One record for every agent

### Identity and ownership
- Unique agent ID and name · current version · business purpose
- Named business owner · named technical owner · named human responsible for oversight
- Provider, model and model version
- Deployment date and last review date

### Risk classification
- Intended use · whether it falls into an EU AI Act high-risk category (Annex III)
- People or groups affected
- Potential impact on safety, employment, credit, insurance, access to services or fundamental rights
- Risk assessment and approval status
- GDPR impact assessment status, where personal data is involved

### Authority and permissions
- Systems the agent can access · data categories it can read
- Actions it can perform · actions it is prohibited from performing
- Credentials or service accounts used
- Maximum financial, operational or decision-making authority
- Human approvals required before consequential actions
- Separation-of-duties controls
- Credential expiration and revocation status

### Human oversight
- Who supervises the agent · what that person is expected to review
- When approval is mandatory
- How the agent can be overridden, paused or terminated
- Evidence that the overseer has appropriate authority and training

### Testing and controls
- Pre-deployment testing results · accuracy and reliability tests
- Bias or discrimination testing, where relevant
- Security and prompt-injection testing
- Known limitations · foreseeable misuse scenarios · mitigations implemented
- Date and result of the latest control review

### Operational evidence
- Actions performed during the audit period · tools and systems invoked · data sources used
- Human approvals and overrides · policy violations or blocked actions
- Errors and failed executions · material outputs or decisions
- Changes to prompts, models, tools, permissions or autonomy

High-risk systems must support appropriate logging, human oversight, risk management and
operational monitoring (Reg. (EU) 2024/1689).

### Incidents and remediation
- Security, privacy, safety or compliance incidents · date detected
- People or systems affected · whether the agent was suspended
- Root cause · corrective action
- Regulatory or provider notification status · evidence that remediation was completed

### Transparency
- Whether users are told they are interacting with AI · where and how the disclosure appears
- Whether AI-generated content is marked where required
- Evidence that disclosures were tested and remain active
- (Article 50 transparency obligations applicable since 2026-08-02)

### Lifecycle status
- Approved operating period · next recertification date
- Last access review · last risk review
- Retirement or deletion plan · retention period for logs and personal data
- Final approval signature or electronic attestation

## Compliance posture

No single report can guarantee that a regulator will consider an organization compliant. This
structure gives an auditor the principal evidence needed to evaluate AI inventory, risk
management, permissions, oversight, logging, transparency, monitoring and incident response
under the EU AI Act and GDPR — and it is what the enterprise customers of Instinct's clients
will ask for, whether or not the Act reaches the client directly.

## Reference rendering

The demo's **Audit Register** stop (demo v5.0, `docs/demo/src/shell-v7.html`) renders this spec
against the Driftline seed: six-question page one, executive inventory, computed control
verdicts, one standardized record per agent (fully populated for the active agent; draft,
recommended, and retired agents show their honest partial states), and the attestation chain
underneath. One control exception is deliberately left visible — a register where everything
passes is a register nobody believes.
