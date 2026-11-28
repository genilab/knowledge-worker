---
name: project-maintain
description: Initialize a project from its existing or cloned folder through an interactive intention, requirements and implementation-planning process; validate its baseline without overwriting existing work.
---

# Initialize Project

During baseline installation, retain the reusable document-maintain package. After the target has its skill baseline and its own AGENTS.md, run `python3 -B skills/document-maintain/code/inherit_writing.py TARGET` from the approved source checkout. A clone that already contains the approved baseline can run this command against itself with `.` as the target. The installer transfers the versioned writing files and pull-request check, and adds the target-relative guide link. Review any reported file conflict before merging. Record the writing baseline version and upstream revision in the target requirements. Keep project supplements separate. Run `python3 -B skills/document-maintain/code/validate_writing.py` from the target during initialization and every Validate project action. Record the counts and findings in Latest Automated Validation.

Use `Initialize project [name]` in the intended project folder. A cloned
baseline is a supported starting point; do not offer or require a separate
Create project action. Inspect the real target folder before changing it.
Resolve all project paths from the target root, wherever it is cloned. Treat
the cloned repository URL and source definitions as baseline provenance, not
the target's identity or release destination. Confirm the target destination
before changing a remote or publishing; never push to the inherited source
remote merely because it is configured. Reassess copied validation statuses
against the target rather than treating source evidence as target acceptance.

For an existing child or a new extension, follow the [TeamK project layout](../document-maintain/docs/project-layout.md). Record the immediate parent and inherited layout version, declare domain folders and add a stable layout requirement. Install the portable files from the parent. Run the target layout checker with `--baseline PATH` pointing to that parent, then run local writing, catalog and domain checks. Repeat for each descendant. Record each project’s own results.

## Initialization workflow

1. **Inspect.** Resolve target identity, existing files, baseline source and
   destination. Preserve existing work and Git history; distinguish the source
   and destination repositories. Ask for missing identity or release profile
   rather than guessing. A copied controller is not yet an initialized target.
   For both existing folders and clones, identify the baseline source and capture
   its configured `source_only_skills` and source identity before target definitions
   can replace copied configuration. If unavailable, report the gap and obtain
   the source configuration or human clarification; do not assume the list is empty.
2. **Define intention interactively.** Discuss what the project does, its
   intention and purpose, inputs/results, operating principles, main cycle and
   sub-cycles, operations, actions and skills. Include local/private/public
   release and repository configuration. Record the discussion in
   `assets/docs/definitions.md`: the four-field project header specified by `document-maintain`, followed by
   intention, purpose and a brief overview of the cycle and the activities it covers.
   Use `agent-maintain` to establish the dispatcher in the target's AGENTS.md from the target's agreed actions and available skills.
   Present for HITL review.
   Confirm whether the target is public, private, or local-only; ask when the
   user has not already established this. Record the confirmed release profile
   independently of whether a remote exists. A public project requires a root
   README; a private or local-only project does not unless directly requested.
   Preserve an inherited or existing README and report its applicability; remove
   it only on explicit request. Include the README decision in the plan and
   validation; an absent, unrequested private/local README is N/A.
3. **Derive requirements.** After the human confirms the definitions, work
   interactively from them to identify project structure, capabilities, cycles,
   constraints and acceptance checks. Record a concise Requirements / How to
   check / Status table in `assets/docs/requirements.md`. Keep individual checks and evidence in that register and use one Requirement alignment item in the validation dashboard. Assign stable requirement identifiers. Use PASS, FAILED, PENDING or N/A with an applicability reason. Do not infer a pass without evidence. Present for review.
4. **Propose a plan.** After requirements are confirmed, present a sequence of
   bounded components, dependencies, implementation steps, tests/validation,
   documentation and verification. Ask the human to review the plan before
   implementing. Include the requested post-initialization sequence below, tailored
   to the target. Do not silently create the full solution during initialization.
5. **Review source-only packages in any target.** For both an existing folder and
   a cloned baseline, use the captured source configuration and inspect the
   target for each listed package. Record when a listed package is already absent;
   do not propose removing an absent package.
   Determine target identity from confirmed definitions, not the folder name.
   For a target that is not the source project, explain each detected source-only
   package and recommend its removal; ask the human to decide before removing it
   from the target. If identity is unknown, resolve it before recommending or
   removing anything. For a confirmed source-project target, retain applicable
   source-only packages. Record the decision and any retained exception in target
   validation; reconcile the index and mappings. Never delete from the source.
   Retain the approved reusable skills and their supporting files directly under
   `skills/`. When adapting a clone, do not copy source private data or controller
   portfolio. For either starting point preserve target modifications; inspect and resolve collisions.
   Update target identity, navigation and release configuration. Preserve source provenance in the baseline evidence. Reconcile
   `skills/INDEX.md` through `skill-index`. A source revision or manifest may
   support later synchronization; do not overwrite customized skills silently.
6. **Validate the baseline.** Check the current configuration against the requirements. Flag obsolete assumptions and missing criteria for the definitions header, AGENTS.md Operations, dispatcher ownership and portfolio paths when applicable. Check actual folder/file placement, the three
   project documents, flat skill inventory, links and the configured cycle/action/
   workflow/skill map in AGENTS.md against the format and routing checks in `agent-maintain`. Run the index-freshness step in
   [project-verify](../project-verify/SKILL.md) for every project index. For the skills index, compare active packages with their alignment cells and evidence links. Record the catalog findings in the single Skill alignment item. Replace the Latest Automated Validation section with the date, baseline scope, results and outstanding findings. Keep review items in the status table and pending actions in
   `assets/docs/validation.md`, preserving the canonical section and review-row
   order specified by project-verify even for partial runs. Consolidate findings
   into those rows and actionable pending items; do not add ad hoc review rows.
   Report missing evidence honestly. A basic pass
   does not substitute for Verify all or human approval.
7. **Present the result.** Show the definition, requirements, plan and baseline
   findings. The human decides whether to advance. If the owning project has an
   available portfolio-management skill, invoke it to update its own dashboard;
   a different target does not require that dashboard capability.

`Validate project` runs step 6 as an assessment without changing implementation.
`Verify all` routes to `project-verify` for the comprehensive review.

## Post-initialization plan

After the human reviews the initialization plan, carry out approved bounded
steps in order, preserving source provenance and target work. Use the baseline
identified during inspection and approved for this target. Record its source
and revision or manifest in the target's migration evidence. If the approved
source is unclear, resolve it before importing packages. Legacy skills are references, not packages to
adopt wholesale; do not overwrite them or silently discard customizations:

1. Import approved reusable baseline packages and supporting files, excluding
   source-only packages as decided above; preserve the source and record its revision.
2. Reconcile target definitions, purpose, operations, requirements and project
   documentation with the reviewed decisions and configured conventions.
3. Map each target requirement to an authoritative baseline skill, a missing
   capability, or an unresolved decision. Inventory legacy skills and retain their
   files, tests, provenance and customizations as references. Design only the
   additional skills required by the target's reviewed requirements, as new
   packages using `skill-maintain`; consult legacy material for evidence, useful
   behavior and edge cases rather than importing it as the implementation.
   Preserve imported baseline packages. If a target need conflicts with one,
   document the conflict and propose a separate extension or adaptation for human
   review; do not silently alter the baseline. Validate new packages against their
   own requirements and reconcile the flat catalog through `skill-index`.
   Historical status is not evidence of the new implementation's behavior.
4. Reconcile the target's `AGENTS.md` and master index with its actual actions,
   navigation, controls and applicable skills. Keep target-specific instructions.
   Do not create directory-level README files as part of initialization; use
   the configured indexes and controls for navigation and documentation.
5. When applicable or requested, use `infographics-maintain` and
   `readme-maintain` to create or revise the infographic and README, retaining
   editable sources, provenance and evidence. Public targets require both;
   private/local targets do not require a README unless directly requested.
6. Run `Validate project`, test changed components against requirements, and
   record automated findings and pending human decisions. Use `project-verify`
   when full verification is requested; basic validation is not acceptance.
7. Prepare a commit and release only within the user's authorized scope and
   configured destination, after checks and required human decisions. A plan or
   initialization alone does not authorize a push or publication.
