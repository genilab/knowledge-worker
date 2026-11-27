# Knowledge-worker project instructions

Knowledge-worker is a human-governed, agent-based knowledge manager. Its
knowledge base is structured as one folder per topic under
[knowledge/](knowledge/): `knowledge/{topic}/`. Topics are connected through
explicit, source-aware relationships. The project index shows the current
controls and initialization state.

The [project definitions](assets/docs/definitions.md) are authoritative for intention, purpose, configuration and the operating model. Use the [requirements](assets/docs/requirements.md) for acceptance criteria and the [validation record](assets/docs/validation.md) for evidence and human decisions.

## Operations

### Operating cycle

1. **Intention** — Agree on the problem and intended outcome.
2. **Requirements** — Define observable acceptance criteria and review the resulting plan.
3. **Implementation** — Carry out an approved step and test its result.
4. **Validation** — Check the work against its requirements and record findings.
5. **Documentation** — Update the affected project records and applicable artifacts.
6. **Verification** — Assess the project end to end and review its evidence with the human.
7. **Release** — Check readiness and obtain authorization for the configured destination.

Each stage produces evidence for human review. Enter the cycle through the action the user requests.

### Action dispatcher

This table is the authoritative mapping of cycles, subcycles, actions, workflows and skills. Match the request to an action and read its linked skill. The [skills index](skills/INDEX.md) lists reusable baseline capabilities. Knowledge-domain actions are pending the supplied prior-version skills; do not invent their workflow or agent behavior.

| Cycle | Subcycle | Action | Workflow | Owning skills |
| --- | --- | --- | --- | --- |
| Intention and requirements | Project initialization | Initialize project | Inspect folder/clone → establish the four-field definitions header and agree on requirements → establish target dispatcher → plan baseline, skills and documentation → basic validation → execute approved plan steps | [project-maintain](skills/project-maintain/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md), [skill-index](skills/skill-index/SKILL.md) |
| Intention and requirements | Prior-version incorporation | Study supplied skills | Inventory → extract roles, inputs, outputs, decisions and safeguards → map reusable patterns → define knowledge workflows and skill packages → present for human review | [document-maintain](skills/document-maintain/SKILL.md), [skill-maintain](skills/skill-maintain/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md) |
| Knowledge operations | Topic graph | Ingest, curate, relate, retrieve or audit knowledge | Pending prior-version skill study; preserve source provenance and require the defined human-review boundary | To be created after prior-version skill analysis. |
| Implementation | Bounded component | Request approved plan step | Implement → test → assess → human review | Select from the [skills index](skills/INDEX.md) for that component. |
| Validation | Basic project check | Validate project | Check structure, definitions schema, controls, dispatcher routes and freshness of all project indexes → refresh the latest automated summary and review findings | [project-maintain](skills/project-maintain/SKILL.md) |
| Documentation | Project documentation | Maintain documentation | Maintain the four-field project header and maintain the cycle overview → reconcile affected routes and applicable artifacts | [document-maintain](skills/document-maintain/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md), [readme-maintain](skills/readme-maintain/SKILL.md), [infographics-maintain](skills/infographics-maintain/SKILL.md) |
| Verification | Full project check | Verify all | Review plan → verify the definitions schema, requirements, artifacts, dispatcher routes and freshness of all project indexes → record individual checks in requirements.md and summarize the latest automated run → review Requirement alignment → review Skill alignment from the skills index → continue guided review | [project-verify](skills/project-verify/SKILL.md), [skill-index](skills/skill-index/SKILL.md) for package alignment, [agent-maintain](skills/agent-maintain/SKILL.md) for dispatcher assessment |
| Release | Release readiness | Maintain release | Prepare → validate → authorize → release | [release-maintain](skills/release-maintain/SKILL.md) |
| Skills | Skill lifecycle | Create skill; Validate skill | Create or assess the package → refresh catalog and package alignment evidence → reconcile affected dispatcher routes → review | [skill-maintain](skills/skill-maintain/SKILL.md), [skill-index](skills/skill-index/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md) for route changes |
| Skills | Catalog maintenance | Refresh skills index | Compare active packages with their evidence → update per-skill alignment → reconcile the single Skill alignment item | [skill-index](skills/skill-index/SKILL.md), [project-verify](skills/project-verify/SKILL.md) for the dashboard summary |
| Documentation | Agent instructions | Maintain AGENTS.md | Create, revise or assess the repository entry point and check its routes | [agent-maintain](skills/agent-maintain/SKILL.md) |

## Working agreements

Implement approved work in bounded steps. Preserve source provenance, project-specific customizations and independent repository boundaries. Use configured project-relative paths and source-only capabilities only where applicable. Record human acceptance only after explicit confirmation. Obtain explicit authorization for publication to the configured destination.
