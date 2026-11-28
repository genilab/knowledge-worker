---
name: skill-index
description: Maintain the flat skills index with a clear trigger and short description for every active skill; use after skill changes or when the index is revised.
---

# Index Skills

Enumerate actual `skills/{name}/SKILL.md` packages. Read their descriptions and
instructions and maintain `skills/INDEX.md` as one table with columns Skill,
Trigger, Short description and Requirement alignment. Each skill appears once with a working relative
link, useful selection trigger and concise description of what it does. Remove
stale entries; retain available but incomplete skills without implying readiness.
For each skill compare its own requirements in docs/definitions.md with the implementation and docs/validation.md. In its alignment cell identify applicable project requirements, summarize what the evidence supports and the most important gap, and link to the package validation record. Use FAILED for confirmed gaps, PENDING for outstanding checks or missing evidence, PASS for fully supported applicable requirements, and N/A with a reason when none apply. Refresh the cell when requirements, behavior or evidence changes.

Before reporting alignment, compare each cited project requirement ID with
`assets/docs/requirements.md`. Replace obsolete mappings with supported current
ones; if none applies, label the assessment as package-level. Do not treat
historical source-project passes as proof of target behavior.
Skill alignment is a package assessment: do not require scenario or
target-specific evidence for a pass. Record any actual missing package details
and avoid presenting static alignment as proof of execution or project readiness.

After updating the table, follow the Skill alignment reporting step in `project-verify` to reconcile the existing dashboard row. For an automated skill alignment run, refresh Latest Automated Validation with its scope and findings. Count each active package once, link to this index and identify outstanding evidence. Apply the reporting step directly without starting a full verification cycle. If the assessed scope or findings changed, mark the aggregate human decision pending for the next review. Preserve package evidence and other review decisions.

When a package is added, renamed or removed, or its trigger changes, check the affected AGENTS.md routes. Use `agent-maintain` for dispatcher changes within the requested scope. During assessment, report stale routes with their action names. Check links and present material changes for human review.
