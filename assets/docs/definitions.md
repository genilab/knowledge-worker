---
project: Knowledge-worker
source_only_skills: []
release_profile: local
project_github: null
---

# Knowledge-worker Definitions

## Intention

Create a human-governed, agent-based knowledge manager whose knowledge base is
organized by topics and connected as a graph. It must turn supplied knowledge
and operating skills into traceable, reusable actions and workflows.

## Purpose

- Capture knowledge with its source, context, and confidence preserved.
- Organize knowledge into explicit topic nodes and typed relationships.
- Let specialized agents retrieve, curate, reconcile, and maintain knowledge
  within clear human-review boundaries.
- Convert the prior-version skills the user supplies into documented
  definitions, operating workflows, and project skill packages.

## Knowledge model

The knowledge base lives under `knowledge/{topic}/`. Each topic folder will
contain the standard files and subfolders established from the prior-version
reference skills. It will be self-contained with a stable identifier, scope,
source references, claims or notes, relationships, and review state.
Relationships will form the cross-topic graph; no fact may be silently detached
from its source or topic context. The exact internal schema, relationship
vocabulary, and storage/query implementation remain to be defined after the
prior-version skills are studied.

## Operating model

The project uses the standard intention → requirements → implementation →
validation → documentation → verification → release cycle. Its domain actions
are ingest knowledge, curate topics, maintain relationships, retrieve answers,
and audit knowledge quality. Initial action workflows are intentionally
provisional: the supplied prior-version skills are the evidence base for
defining their agent roles, inputs, outputs, handoffs, safeguards, and
project-specific skill packages.

## Initialization boundary

This is a local, unconnected project initialized from a reusable baseline. Its
portfolio-controller package was intentionally excluded.
No prior-version skills have yet been received, assessed, or incorporated.
