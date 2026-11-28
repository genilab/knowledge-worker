---
name: info-learn
description: Register supplied documents in a topic with source links, summaries and optional useful transcriptions.
---

# Learn Information

Read [the knowledge schema](../topic-create/docs/knowledge-schema.md), owned by topic-create, and the [learning guidelines](docs/learning-guidelines.md). Resolve the project root as the directory containing this package's `skills/` tree, and use its `knowledge/` directory and root `INDEX.md`. Keep managed topic records and all writes inside the root, including when resolving symlinks. An explicitly supplied external original may be read in place when authorized. Preserve its reference. Before writes, confirm the topic and the master index's Knowledge topics table. Preserve existing content and source locations.

## Workflow

1. Resolve the existing topic and each supplied document, original source and safe document ID. Do not create a topic or retrieve additional material without authorization.
2. Before writing, read the topic overview, its document entries and their information records; confirm a compatible index, valid paths and write access. Create a missing `source/` only for a valid existing topic when registration proceeds. Check existing source references and filenames for duplicates and collisions. An identical registration is a no-op; never overwrite a different record or silently merge, and report ambiguity. If an existing record needed for the aggregate summary is unreadable or malformed, stop that registration before writing and report it.
3. For each accessible document, prepare `source/{document-id}_info.md` with valid YAML front matter containing the original `source` and a one-line `summary`, followed by source-backed Summary and Description. Retain a supplied Drive or shared-folder link exactly. Do not invent content from an unread source.
4. Decide for each document whether a transcription would simplify processing or preserve ephemeral content. If useful and accessible, create `source/{document-id}_source.md` and link it from the information record; retain the original source link. Otherwise omit the file and report the decision. Store any authorized local copy of the original under the same `source/` folder without overwriting existing files.
5. Update topic `info.md`: add a `source/`-relative linked document bullet whose decoded one-line summary exactly matches its front matter; refresh the topic Summary from all registered document records. Preserve other document entries and the master index's reports table. If a source is inaccessible, report the gap rather than fabricate coverage.
6. Check each completed registration: parse front matter, compare original source and one-line summaries, resolve the topic and optional transcription links, confirm the aggregate summary covers all readable registered records, and check preservation of unrelated content. Report any incomplete writes or failed checks honestly; do not claim success. Repeat independently for every supplied document and report each result, original source reference, transcription decision and unresolved issue. Do not create `ideas.md` or `references.md`.

## Boundary

Document registration and source-backed descriptions; does not create topics, browse independently, generate reports or alter original sources.
