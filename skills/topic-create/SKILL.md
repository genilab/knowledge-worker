---
name: topic-create
description: Create one topic node and index entry when asked to create a knowledge topic; preserve existing topics.
---

# Create Topic

Read [the knowledge schema](docs/knowledge-schema.md). This skill owns the shared topic schema; coordinate changes with learning and display skills. Resolve the project root as the directory containing this package’s `skills/` tree, and use its `knowledge/` directory and root `INDEX.md`. Resolve paths relative to that root, not to a machine-specific location. The knowledge directory may be absent in a fresh clone; topic creation creates it when needed. Reject path escapes and symlinks outside the root. Before writes, confirm ownership and the master index Knowledge topics / Topic / Scope table.

## Workflow

1. Read the schema and resolve the supplied name, scope and normalized ID. Request missing scope or resolve ambiguous identity before writing.
2. Check the knowledge root and master index for ID/display-name collisions, invalid path segments, an existing destination and a compatible table. On any collision, report it without overwriting or merging. Confirm the index can be updated before creating the topic.
3. Create the topic directory, its `info.md` and empty `source/` subfolder using the schema. Summarize the confirmed topic scope and leave its Documents list empty; do not invent knowledge or create auxiliary files.
4. Add the new valid node to the root master index's Knowledge topics table, with its scope and a relative link to `info.md`. Preserve existing rows, the Knowledge reports table and other content; stop on ambiguous or incompatible index structure.
5. Check that `info.md`, `source/` and the topic index link and scope agree and that the reports table and other entries are unchanged. Report failures and any partial changes without claiming success. Return the node path and fields created for review; learning is a separate action. Explain that an empty `source/` may not survive Git cloning and learning will recreate it when needed.

## Boundary

One complete empty node and an index entry; does not learn sources.
