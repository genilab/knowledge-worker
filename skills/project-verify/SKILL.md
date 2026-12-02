---
name: project-verify
description: Assess a project end to end, maintain its concise verification dashboard and pending actions, and guide a human through results one step at a time.
---

# Verify All

Run `python3 -B skills/document-maintain/code/validate_layout.py` and inspect domain-specific index coverage. Verify the configured identity in AGENTS.md and all three project control titles. Check that requirements and validation evidence apply to this checkout, then review other authored documentation, skill templates, generated guide links and CI for copied project names or dependencies on another checkout. When replacing a reference-project identity, search the working tree’s maintained text and filenames for that name, including installer output and CI. Preserve external references in source material. Record the result in the project validation record.

Run `python3 -B skills/document-maintain/code/validate_writing.py` from the project root. Record its revision, file and warning counts, and baseline or catalog failures in Latest Automated Validation. Review flagged prose in context.

Use `Verify all` for the current project. Inspect the actual project structure,
configuration, requirements and existing assessment; preserve prior human
confirmations unless their content or dependencies have changed.

1. Present a brief plan covering automatic checks and the human review order:
   folder structure; project definitions and requirements; Requirement alignment;
   Skill alignment; master index and other project indexes; AGENTS.md; README.md; infographics. Ask the human to approve or modify it before the review.
2. Run applicable structure, document format, links, skill inventory and unit
   tests when applicable to the configured project. Record actual evidence and failures. Do not claim semantic or behavioral
   verification from file presence. Flag inaccessible and unrun checks as unknown.
   At the definitions-and-requirements review, parse the opening YAML mapping
   in assets/core/definitions.md. Check for exactly one of each approved key
   in the order defined by document-maintain. Report extra, missing, repeated
   or malformed fields as FAILED. Check the project identity, source-only skill
   list against the packages, release profile and configured GitHub destination.
   Record structural evidence separately from unavailable identity or remote
   evidence. Confirm the body covers intention, purpose and cycle overview. Record the result before skill review.
3. **Check index freshness.** Inventory the master index, skills catalogs and other
   project-owned indexes. Include nested indexes and differently named registries
   identified by the project controls. Compare each index in both directions
   with the source it describes. Check for missing, duplicate or obsolete entries,
   resolve paths from the index directory, and check descriptions, ownership and
   status against current records. Record skills-index freshness in the Skill alignment row. Record each remaining index in its own dashboard row with its
   path and evidence. Confirmed discrepancies are FAILED. If evidence is
   unavailable, record PENDING unless another check failed. Mark PASS when all
   applicable checks pass. Route findings to the index owner for correction.
   When the project's master index is configured with knowledge-report and topic
   tables, inventory Markdown reports under `assets/reports/` or the report asset
   group specified in target definitions. Inventory topic overviews under
   `assets/knowledge/`. Flag records or index links left at root-level legacy
   locations. Compare
   each inventory against its table in both directions. Project control documents are not knowledge reports;
   preserve both tables and report missing, stale or misclassified entries.
4. Assess the project end to end against definitions, requirements, actual
   implementation, the Operations dispatcher in AGENTS.md, documents, applicable
   README, source provenance, release profile and existing pending findings.
   During the AGENTS.md review, apply the assessment guidance in `agent-maintain`.
   Check the dispatcher columns and each route
   against the catalog and actual implementing skills. Record discrepancies as findings.
   Reconcile requirements with current configuration before scoring them. Check identifiers for omissions or duplication. Flag obsolete assumptions, changed criteria and missing Operations coverage. During assessment, report proposed requirement changes for review. For an authorized revision, preserve identifiers, append new criteria and refresh affected evidence and human statuses.
   Check each requirement in assets/core/requirements.md. Maintain its stable ID,
   acceptance check, status and evidence there. Use PENDING for unexercised
   behavior and N/A with a reason for inapplicable requirements.
   In validation.md, write one Requirement alignment row linking to the register.
   Reconcile counts across all four statuses and summarize outstanding evidence.
   Set automated status to FAILED for any failure, otherwise PENDING for any
   pending result or incomplete coverage, PASS when all applicable checks pass,
   or N/A when all are inapplicable. For skill alignment, assess the current package criteria from its instructions, files, links and available checks. Human acceptance belongs in the dashboard's human column. Use the skill-index workflow to reconcile each active package's requirements, project coverage, status and evidence in skills/INDEX.md. In validation.md report one Skill alignment item with a link, totals and remaining gaps. Apply the same roll-up rule as Requirement alignment and include catalog freshness in the outcome.
   Always record README.md and infographics as the final two review items after
   AGENTS.md. For public projects, both are required and must be assessed; missing
   required artifacts are FAILED. For private or local projects with no request
   for either, mark each N/A with a reason. Assess an existing or explicitly
   requested README or infographic when applicable. Mark missing evidence and
   user decisions clearly.
   Never assume a cloned target is complete or discard project customization.
5. Update `assets/core/validation.md` with these sections in order: Pending Actions, Latest Automated
   Validation, Validation Status. After an automated run, replace the latest
   summary with its date, scope, outcome, supporting checks and unresolved
   findings. For a partial run, name the scope. Keep the existing summary during
   human-only reviews. Reserve table rows for review items. Check the section
   order and that the table contains no run-summary row. Use these columns in order: Element, Evidence /
   attention required, Automated Validation, Human Validation. Include evidence
   and needed action in the attention column. Use PASS, FAILED or PENDING for
   each validation column independently. PASS requires applicable checks to
   pass or explicit human confirmation respectively; FAILED records a failed
   assessment, and PENDING covers unrun, incomplete or inaccessible checks or
   review. Use N/A with a reason when a check or review does not apply. Do not
   infer human approval from automated checks. Pending actions
   list concrete remaining work and can become empty when resolved.
   Use this exact review-row order: Folder structure; Project definitions and
   requirements; Requirement alignment; Skill alignment; Master index
   (INDEX.md); any other project-owned indexes in a deterministic order;
   AGENTS.md; README.md; Infographics. Keep README.md and Infographics last.
   Place detailed findings under the applicable row or in Pending Actions, not
   as extra rows that interrupt the sequence. Use one Requirement alignment and
   one Skill alignment row. Pending Actions are concise actionable list items.
   Partial automated checks must preserve this layout and mark unassessed work
   PENDING; they must not imply full verification or human acceptance.
6. Present the next item and its evidence. `Start process` resumes the review;
   `Verified` records human PASS only for the current item and current version, updates the
   report, then presents the next item. For Requirement alignment, present the summary once. Confirmation accepts the assessment as reported and advances to Skill alignment. Present the skill totals and findings once. Its confirmation advances to the master index. Individual requirement outcomes change only with new evidence. Discuss and apply authorized corrections
   step by step; recheck affected evidence before continuing. Do not invent human
   approval. Keep results and pending actions visible if access is unavailable.
7. Update the owning project's index status using evidence, without silently
   changing implementation or authorizing release. Keep evidence in the owning project.
