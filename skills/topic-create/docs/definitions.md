# topic-create Definitions

## Purpose

Create one topic node and index entry when asked to create a knowledge topic; preserve existing topics.

## Operation

One complete empty node and an entry in the master index topic table; does not learn sources. This package owns the shared knowledge schema used by topic creation, learning and display. Resolve roots through the owning project configuration.
The package is instruction-only; no Python runtime is required.

## Requirements

- **Format:** Use name/description frontmatter, one H1 and a bounded workflow; keep definitions to Purpose, Operation and Requirements.
- **Guidelines:** Resolve configured roots, preserve source/host content and require a decision for ambiguous changes.
- **Structure:** Keep SKILL.md, docs/definitions.md and docs/validation.md; maintain one selection entry.
- **Operation:** Reject collisions, path escapes and missing scope before writes.
- **Operation:** Create the topic `info.md` and empty `source/` subfolder, add the topic to the master index and check consistency while preserving knowledge-report entries and other content.
