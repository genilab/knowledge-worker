# Document Learning Guidelines

Apply the shared [knowledge schema](../../topic-create/docs/knowledge-schema.md)
to each supplied document, regardless of its format or subject.

1. Resolve the existing topic, original source and safe document ID. Preflight
   existing document records needed for the aggregate summary. Read only
   available, supplied or explicitly authorized content; report access gaps.
2. Create one document information file under the topic's `source/` with `source` and one-line `summary` in
   YAML front matter and source-supported Summary and Description sections.
   Preserve a Google Drive or shared-folder original link exactly. Do not invent
   a summary for unread content.
3. Decide for this document whether a transcription improves later processing or
   protects ephemeral information. Create `source/{document-id}_source.md` only when
   useful and content is accessible; report the decision and any extraction
   limitations. An original link must remain in the front matter.
4. Add one linked document bullet to the topic's `info.md`, using exactly the
   same one-line summary as the document front matter. Update the topic Summary
   using the topic and all registered document records, preserving other entries.
   If an existing record cannot be read or parsed, stop before the new write and
   report the gap rather than replace the summary with incomplete coverage.
5. Check existing source identities and filenames to avoid duplicates and
   overwriting. Preserve original material and unrelated records. When multiple
   documents are supplied, execute these steps for each; identical existing
   registrations are no-ops, while different colliding records require an
   explicit update. Verify source, summary and links and report each result,
   inaccessible source, conflict and transcription decision.

Visuals, reports and reviews are separate, explicitly requested work. No
`ideas.md` or `references.md` is part of the base format.
