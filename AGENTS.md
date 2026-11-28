# Knowledge-worker project instructions

Apply the [TeamK writing guide](skills/document-maintain/docs/writing-style.md) to project-authored documentation, instructions and generated prose. Preserve supplied text and quotations. Record domain conventions in a separate project supplement. Run `python3 -B skills/document-maintain/code/validate_writing.py` during project validation and full verification.

Follow the [TeamK project layout](skills/document-maintain/docs/project-layout.md) in this project and its descendants. Run `python3 -B skills/document-maintain/code/validate_layout.py` during project validation and verification.

Knowledge-worker is a human-governed, agent-based knowledge manager. Its
knowledge base is structured as one folder per topic under
`knowledge/`: `knowledge/{topic}/`. The [master index](INDEX.md) lists knowledge reports and topics.

The [project definitions](assets/docs/definitions.md) are authoritative for intention, purpose, configuration and the operating model. Use the [requirements](assets/docs/requirements.md) for acceptance criteria and the [validation record](assets/docs/validation.md) for evidence and human decisions. Resolve all project paths relative to this file's directory. A clone can be initialized for a different target; its copied project identity, repository and validation evidence describe the source until adapted, not the new target.

## Operations

### Operating cycle

The knowledge cycle describes the intended use of the knowledge base:

1. **Create a topic** — Establish a scoped topic with `info.md` and a `source/` subfolder, and add it to the master index.
2. **Learn information** — Register each supplied document under the topic's `source/` with its original source, summary, description and an optional useful transcription; update the topic overview.
3. **Search information** — Inspect topics or search registered records for a question and return attributed findings.
4. **Create reports** — Use registered evidence to create a cited report and register it in the master index for human review.

Actions may be requested independently when their preconditions hold. Only
explicit requests mutate knowledge, and humans retain decisions
and review. No agent runtime or parallel workers are required.

The project-development lifecycle governs changes to the system itself:
**Intention → Requirements → Implementation → Validation → Documentation →
Verification → Release**. Establish the outcome and acceptance criteria,
implement and test bounded work, record and review evidence, and obtain
authorization before release. Enter either cycle through the requested action.

### Action dispatcher

This table is the authoritative mapping of cycles, subcycles, actions, workflows and skills. Workflow summaries belong here and detailed procedures in their owning skills; do not create a separate workflow directory as part of project maintenance. Match the request to an action and read its linked skill. The [skills index](skills/INDEX.md) lists available capabilities. The [knowledge schema](skills/topic-create/docs/knowledge-schema.md) defines topic and document records.

| Cycle | Subcycle | Action | Workflow | Owning skills |
| --- | --- | --- | --- | --- |
| Intention and requirements | Project initialization | Initialize project | Inspect folder/clone → confirm target public/private/local profile and README applicability → establish definitions, requirements and dispatcher → plan baseline and documentation → validate | [project-maintain](skills/project-maintain/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md), [skill-index](skills/skill-index/SKILL.md) |
| Intention and requirements | Prior-version incorporation | Study supplied skills | Inventory → extract roles, inputs, outputs, decisions and safeguards → map reusable patterns → define knowledge workflows and skill packages → present for human review | [document-maintain](skills/document-maintain/SKILL.md), [skill-maintain](skills/skill-maintain/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md) |
| Knowledge operations | Create a topic | Create topic {name} | Resolve schema → preflight ID, scope and index → create topic info.md and source/ → add index entry → check preservation and report. | [topic-create](skills/topic-create/SKILL.md) |
| Knowledge operations | Learn information | Learn info about {topic} | For each document: preflight topic and source → create document info under source/ → decide transcription → update topic summary and list → check consistency and report. | [info-learn](skills/info-learn/SKILL.md) |
| Knowledge operations | Search information | Show knowledge [ALL or topic] | Inspect topics → show source-backed information and report gaps. | [knowledge-show](skills/knowledge-show/SKILL.md) |
| Knowledge operations | Search information | Search knowledge {query} [in {topic}] | Search indexed records → inspect evidence → return citations and coverage gaps. | [knowledge-search](skills/knowledge-search/SKILL.md) |
| Knowledge operations | Create reports | Create report {purpose} [from {topics}] | Inspect registered evidence → write a cited report → register it in Knowledge reports → verify and return for review. | [report-create](skills/report-create/SKILL.md) |
| Implementation | Bounded component | Request approved plan step | Implement → test → assess → human review | Select from the [skills index](skills/INDEX.md) for that component. |
| Validation | Basic project check | Validate project | Check structure, definitions schema, controls, dispatcher routes and index freshness → record findings in the canonical validation sequence → review results | [project-maintain](skills/project-maintain/SKILL.md), [project-verify](skills/project-verify/SKILL.md) for report format |
| Documentation | Project documentation | Maintain documentation | Maintain the four-field project header and cycle overview → reconcile routes and applicable artifacts; README work only when applicable or directly requested | [document-maintain](skills/document-maintain/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md); [readme-maintain](skills/readme-maintain/SKILL.md) and [infographics-maintain](skills/infographics-maintain/SKILL.md) when applicable |
| Documentation | Public README | Maintain README {project} | Use the current README format → derive target-specific content and verified banners → check links and evidence → present for review. | [readme-maintain](skills/readme-maintain/SKILL.md) |
| Documentation | Infographics | Maintain infographic; Learn infographic template | Select an evidenced layout → apply the approved panel style → check readability and meaning → record review. | [infographics-maintain](skills/infographics-maintain/SKILL.md) |
| Verification | Full project check | Verify all | Review plan → verify the definitions schema, requirements, artifacts, dispatcher routes and freshness of all project indexes → record individual checks in requirements.md and summarize the latest automated run → review Requirement alignment → review Skill alignment from the skills index → continue guided review | [project-verify](skills/project-verify/SKILL.md), [skill-index](skills/skill-index/SKILL.md) for package alignment, [agent-maintain](skills/agent-maintain/SKILL.md) for dispatcher assessment |
| Release | Release readiness | Maintain release | Prepare → validate → authorize → release | [release-maintain](skills/release-maintain/SKILL.md) |
| Skills | Skill lifecycle | Create skill; Validate skill | Create or assess the package → refresh catalog and package alignment evidence → reconcile affected dispatcher routes → review | [skill-maintain](skills/skill-maintain/SKILL.md), [skill-index](skills/skill-index/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md) for route changes |
| Skills | Catalog maintenance | Refresh skills index | Compare active packages with their evidence → update per-skill alignment → reconcile the single Skill alignment item | [skill-index](skills/skill-index/SKILL.md), [project-verify](skills/project-verify/SKILL.md) for the dashboard summary |
| Documentation | Agent instructions | Maintain AGENTS.md | Create, revise or assess the repository entry point and check its routes | [agent-maintain](skills/agent-maintain/SKILL.md) |

## Working agreements

Implement approved work in bounded steps. Preserve source provenance, project-specific customizations and independent repository boundaries. Use configured project-relative paths and source-only capabilities only where applicable. Record human acceptance only after explicit confirmation. Obtain explicit authorization for publication to the configured destination.

Do not create directory-level README files as navigation or placeholders. Keep
knowledge navigation in the topic table of the root `INDEX.md`, the knowledge
schema in the `topic-create` skill package, and skill instructions in their
packages. The master index contains a Knowledge reports table for reports
created from knowledge, followed by a Knowledge topics table. Project control
documents are linked above, not listed as knowledge reports. Topic creation
preserves the reports table. Report creation adds its entry while preserving
the topic table and other content. Do not create
a topic index under `knowledge/`.
A README requires an applicable project release profile or a direct request;
create a nested README only when the user explicitly requests one.
