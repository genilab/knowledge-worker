# Knowledge Schema

This is the base format for topics and documents of any kind. Paths are
relative to the project root; the root `INDEX.md` lists knowledge reports and
topics. No topic-linking feature or separate topic index is required.

## Layout

```text
assets/knowledge/{topic-id}/
├── info.md
└── source/
    ├── {document-id}_info.md
    └── {document-id}_source.md    # only when a transcription is useful
```

Create `assets/knowledge/` when creating the first topic. A newly created topic
contains `info.md` and an empty `source/` subfolder.
Each registered document adds one `source/{document-id}_info.md`. A
transcription is optional and its decision is made separately for each document.
Do not create `ideas.md` or `references.md` as part of the base format. Original
documents kept locally for the topic also belong in `source/`; externally hosted
originals may remain in place and retain their original links.
Git does not retain empty directories: after a clone, the learning action may
create a missing `source/` for an otherwise valid topic. Do not add a
placeholder file solely to retain that directory.

## Identifiers

Use stable, collision-free topic and document IDs: trim whitespace, lowercase
ASCII letters, replace runs of spaces or punctuation with `-`, and trim leading
or trailing hyphens. IDs consist of lowercase ASCII letters, digits and internal
hyphens. If the result is empty, reserved, ambiguous, would discard meaningful
non-ASCII text, or collides with an existing ID or file, ask for a safe ID or
clarification. Do not overwrite or silently merge. Do not rename an existing ID
without an explicit request.

## Topic `info.md`

```markdown
# {topic name}

- Topic ID: `{topic-id}`
- Scope: {scope}

## Summary

{A concise summary of the topic and its registered documents.}

## Documents

- [{document title}](source/{document-id}_info.md) — {one-line document summary}
```

For an empty topic, describe its confirmed scope in Summary and leave Documents
empty. For each registration, update Summary to reflect the topic and all
registered documents, using their records as evidence. Preserve other entries.
The document bullet's one-line summary must exactly match the `summary` field in
that document's front matter after YAML and Markdown decoding. Escape titles and
summaries as needed for valid Markdown, including table delimiters in the master
index. Do not invent content for unread sources. If an existing document record
needed for the aggregate summary cannot be read or parsed, report the problem
and stop that registration before writing rather than replacing the topic summary
with an incomplete one.

## Document `source/{document-id}_info.md`

```markdown
---
source: "{original URL or project-relative source path}"
summary: "{one-line document summary}"
---

# {document title}

## Summary

{Concise source-backed summary.}

## Description

{Content, context and useful classification/search terms supported by the source.}
```

Use valid YAML quoting and keep `summary` to a single line. `source` identifies the original: retain a supplied
Google Drive or shared-folder URL exactly; use a portable project-relative path
for a local source within the project, resolved from the project root. Markdown
links in records resolve from the file containing the link; a transcription link
in a document record points to its sibling `{document-id}_source.md`. If the only usable source is outside the
project, retain its supplied reference without claiming it is portable. For
inline text without a durable original, use `source: null` and describe its
origin honestly; decide whether transcription is needed. Do not replace an
original link with the transcription link. Preserve supplied metadata and useful
locators when available; never infer an author, date or unseen content.

## Optional `source/{document-id}_source.md`

For each document, decide whether a transcription would simplify later processing
or preserve content that may be ephemeral. If useful and content is accessible,
create the source file with a readable transcription and state its origin and any
extraction limitations. Do not call a lossy extraction verbatim or invent missing
content. Link it from the document record while retaining the original `source`
field. If no transcription is useful, do not create a placeholder; report the
decision. If content cannot be accessed, report the gap and do not claim a
content-based summary.

## Preservation and review

Register each supplied document individually. Identify existing registrations
from their original source and existing records; avoid duplicates and never
overwrite a different document. An identical existing registration is a no-op;
if the existing record differs, report the conflict and request a separate
explicit update rather than silently rewriting it. Preflight required paths,
records, permissions and content before mutation. Preserve unrelated content,
report conflicts, and update the topic index only within the explicit requested operation. The
master index reports table is for knowledge reports, not topic document records.
