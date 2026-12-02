---
name: document-maintain
description: Create or revise the minimal documentation required by a project's approved configuration and release profile. Use when a project reaches the Document sub-cycle or when required project documentation changes.
---

# Maintain Documentation

Use the bundled [writing guide](docs/writing-style.md) for authored prose. Use the configured project name in headings and operating instructions. When adapting a reference, carry over its applicable practices and write the guidance for the current project. Use a separate local supplement for domain conventions. Cite sources and retain meaningful uncertainty. The checker flags selected phrases in Markdown as warnings. Mark verbatim passages with Markdown block quotes or double quotation marks. Review the rest of the guide during editing.

Use for `Maintain documentation {project}`.

Apply the [project layout](docs/project-layout.md) when creating or updating project documentation. Declare operational asset groups under `assets/` in the project definitions. Apply the guide's migration steps when a layout revision moves existing assets. Run the layout checker after changes to controls, folders or routes.

## Workflow

1. Read the approved project configuration, intention, requirements,
   implementation evidence, and release profile.
   Resolve the actual project root and its canonical assets/core/ controls.
   Maintain definitions.md, requirements.md and its configured single QA report
   validation.md in that project; preserve existing evidence during migration.
   Use the configured project name in the titles of definitions, requirements and validation. Write each acceptance check against local records. Attribute validation results to the checkout and run that produced them. Label examples and earlier exercises as evidence. Skill definitions and validation belong to their package, and preserved sources retain their attribution.
   Keep README, AGENTS and indexes at their configured locations, and skill
   documents within each skill. Workflow summaries belong in the dispatcher and
   detailed procedures in owning skills, not a separate workflow directory. If target access is unavailable, report PENDING
   and identify the inaccessible target.
   Respect the target's master-index scope: where it lists knowledge reports and
   topics, do not register project control documents as knowledge reports.
   Use exactly four YAML keys in project definitions, in this order: `project`,
   `source_only_skills`, `release_profile`, `project_github`. Use the confirmed
   project name, a list of source-only package names (empty when none), the
   configured release profile and the project's GitHub URL (null for a confirmed
   local-only project without a GitHub destination). Keep narrative in the body.
   This schema applies to project definitions only.
   In project definitions, summarize the cycle and its activities. When documentation changes affect an action,
   workflow or owner, use `agent-maintain` to reconcile the dispatcher.
2. Identify the minimum documentation set required for the project to operate,
   be verified, or be released. Avoid logs and duplicate narrative.
3. Create or revise each required document using approved evidence. Delegate an
   applicable public README to `readme-maintain`.
   Keep individual project requirement checks in requirements.md and reconcile the single Requirement alignment summary in validation.md when evidence changes. When a requirement revision affects a skill, use `skill-index` to refresh its alignment cell from package evidence, then reconcile the Skill alignment summary through `project-verify`.
4. Check each documentation requirement against current content, file
   placement, links, cycle/action mappings and implementation evidence. Record
   findings in the review-item table. Preserve the separate Latest Automated Validation summary between Pending Actions and Validation Status. Its writer refreshes it after an automated run. Use the dashboard columns Element, Evidence /
   attention required, Automated Validation, Human Validation, with PASS, FAILED
   or PENDING recorded independently. Follow project-verify's canonical review-row
   order and consolidate findings into its existing items rather than adding
   ad hoc rows. Coordinate updates with project-verify.
   For Validate/Verify documentation requests, run inspection and these checks
   without rewriting documents; README assessment uses readme-maintain in
   assessment-only mode. Then present the documentation set for HITL review and correct unsupported,
   missing, or obsolete material.
5. Include the approved documentation evidence in the next
   `project-verify` full-project gate. The project assets/core/validation.md is written
   by project-verify; preserve it and link to it rather than regenerating it here.

## Constraints

- Keep documentation minimal, readable, and traceable to approved project
  evidence.
- Do not create a README for a private or local project unless directly
  requested.
- Do not create directory-level README files for navigation, placeholders or
  routine documentation. Use the project's indexes, controls and skill
  packages; create a nested README only on a direct user request.
