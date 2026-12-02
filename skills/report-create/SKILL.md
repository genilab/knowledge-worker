---
name: report-create
description: Create a local, source-backed report for a stated purpose from registered knowledge and add it to the master report index.
---

# Create a Knowledge Report

Use `Create report {purpose} [from {topics}]` when the user requests a saved knowledge report. A search or an answer in chat does not itself request a file.

1. Resolve the project root from this package's owning `skills/` tree. Identify the report question, topic scope and any requested audience or format. Use the root `INDEX.md` to resolve the topics. Collect and inspect evidence through [knowledge-search](../knowledge-search/SKILL.md). If no usable evidence supports the purpose, explain the gap before creating a file or index row.
2. Use a descriptive title and a new `assets/reports/{report-id}.md` by default. Apply the [identifier rules](../topic-create/docs/knowledge-schema.md) to the ID. Use a dedicated asset group under `assets/` if the target definitions specify a different report directory. Resolve symlinks and verify that the group stays inside the project's `assets/` directory, the report stays inside the group and the index stays inside the project root. If existing report records or index rows use the previous layout, report the migration need before writing. Reject unrelated files and ambiguous or conflicting report rows. Preflight both master tables, the destination and write access.
3. Draft the report for the requested purpose. Identify the scope, cite each substantive finding to its document record with a report-relative link, and retain original references where available. For a project-relative original, resolve it from the project root before linking from the report. Attribute disagreements, label inferences and state gaps that affect the conclusion.
4. Prepare one row for the root index's **Knowledge reports** table. Link the title to the report using a path relative to `INDEX.md` in the Report column. List the covered topic names in the Topic column. Escape table delimiters. Preserve all other rows, the Knowledge topics table, topic records and project controls.
5. Recheck the index and destination immediately before writing. A retry with the same requested artifact and matching index row is a no-op. If only one part was written, complete the missing part only after confirming that the existing part matches the intended report. For new work, create the asset group directory if needed, create the report without clobbering an existing file, then apply only the intended index change to the current table. On a conflict or intervening change, preserve existing work and report what needs review.
6. Resolve the report link and its citations, verify the single matching row and compare the topic table and unrelated content with their pre-write state. Return the local report, indexed topics and evidence gaps for human review. Publication or external delivery needs separate authorization.
