---
name: knowledge-show
description: Show topics and source-backed information without changing files.
---

# Show Knowledge

Read [the knowledge schema](../topic-create/docs/knowledge-schema.md), owned by topic-create. Resolve the project root as the directory containing this package’s `skills/` tree, and use its `knowledge/` directory and root `INDEX.md`. Resolve paths relative to that root, not to a machine-specific location. The knowledge directory may be absent in a fresh clone; topic creation creates it when needed. Reject path escapes and symlinks outside the root.

## Workflow

1. Read the Knowledge topics table in the owning project's root `INDEX.md` and node records; identify missing or malformed records without repairing them. Do not use a separate index under the knowledge root.
2. For ALL, present topics and their recorded scopes. For one topic, resolve its identity and show its Summary and Documents list, document descriptions and original source links where available. Report missing or inconsistent records.
3. State when the requested topic or answer is absent. Return the view without changing any file, index, source or validation record.

## Boundary

Read-only topic view with provenance; does not repair or create content.
