---
project: Knowledge-worker
source_only_skills: []
release_profile: public
project_github: https://github.com/genilab/knowledge-worker.git
---

# Knowledge-worker Definitions

## Definitions

**Intention:** Provide a human-governed, agent-based framework to organize,
learn, search and use a topic-structured knowledge base for reports.

**Purposes:**

- Organize knowledge in scoped topics with an overview and a list of registered
  documents and their short summaries.
- Register each document with its original source reference, summary,
  description and an optional useful transcription.
- Help people and agents find and inspect knowledge and create reports from it.
- Provide reusable actions and skills with clear human-review boundaries.
- Let a target project start from a portable clone of the project baseline.

## Knowledge model

The knowledge base lives under `assets/knowledge/{topic}/`. The [knowledge schema](../../skills/topic-create/docs/knowledge-schema.md)
defines one topic `info.md` and a `source/` subfolder containing one
`{document}_info.md` per registered document, with an optional
`{document}_source.md` transcription. The master
`INDEX.md` lists reports created from knowledge and knowledge
topics in separate tables; project control documents are not knowledge reports.
Claims retain source attribution. Connecting related topics is
not a supported feature.

## Operating cycle overview

This project is a reusable baseline: a target project can start by cloning its
repository and running `Initialize project` in the clone. Instructions and
skills resolve paths from the clone's root, independent of machine, parent
folder or hosting environment. Initialization adapts target identity and
configuration while preserving source provenance and existing work. A clone's
inherited remote identifies the source until a target destination is confirmed;
it does not authorize publication there.

The public README uses the user-approved [three-panel knowledge-work infographic](../diagrams/knowledge-worker-two-loop-architecture-v2.png)
as the visual standard. Its connectors and agents are a conceptual illustration,
not proof of topic-linking functionality, a graph database implementation or a
required multi-agent runtime.

The knowledge cycle is **create a topic → learn information → search
information → create reports**. Topic creation establishes a scoped place for
knowledge. Learning retains original source references, summarizes documents,
and decides whether a transcription is useful.
Search finds relevant knowledge, and report creation communicates it for a
purpose. Actions may be requested independently when their preconditions hold.
Show knowledge displays a topic or the inventory. Search knowledge returns
attributed findings from registered records. Create report saves a cited local
report and adds it to the master index for human review. The dispatcher in
AGENTS.md defines actions and human handoffs.

The project-development lifecycle is **intention → requirements →
implementation → validation → documentation → verification → release**.
Intention and requirements establish the outcome and acceptance criteria;
implementation delivers bounded work; validation checks it; documentation
keeps evidence current; verification reviews the project as a whole; and
release delivers only to an authorized destination. Skill maintenance supports
the cycle. Human review and source provenance apply throughout.

The included skill-package validator supports Python 3.12 and 3.15; the knowledge
workflows are instruction-based. The project is distributed under the MIT
license in [LICENSE](../../LICENSE).

## Initialization boundary

Initialize each clone from its own definitions, installed skills and configured release profile. Give the project controls the confirmed target name and assess each requirement against that checkout. Record the target’s validation results and human decisions before release.

## Project folders

The `assets/` directory holds the groups of files Knowledge-worker maintains or generates in its operations. A clone uses its own project identity and the bundled [project layout v2](../../skills/document-maintain/docs/project-layout.md). Create additional asset groups under `assets/` when a workflow needs them.

- `assets/core/` Project definitions, requirements and validation evidence.
- `assets/diagrams/` Project diagrams and briefs.
- `assets/knowledge/` Topic overviews and their registered source records.
- `assets/reports/` Cited knowledge reports created on request and listed in the master index.
