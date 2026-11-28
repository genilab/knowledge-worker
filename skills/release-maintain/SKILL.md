---
name: release-maintain
description: Prepare, revise and verify a consistent release package against requirements and destination configuration. Execute only an explicitly authorized release; validation-only requests never deploy.
---

# Maintain Release

Use for `Maintain release {project}`.

## Modes

Creation and revision run the build workflow, consistency checks and the
Verification Workflow below. `Validate release {name}` and
`Verify release {name}` run only the Verification Workflow: inspect the
implementation, assess every applicable requirement, record evidence and
report gaps. Do not silently repair implementation, activate or release it.
Updating the existing validation record and status/index is allowed; findings
do not constitute human approval. Resolve failed checks before advancement.
This skill owns both maintenance and assessment; do not invoke itself as a
separate validation skill or restart its build workflow from verification.

## Build Workflow

1. Read the configured release profile, destination, approved project index,
   implementation evidence, documentation, and validation record.
2. Define the proposed release scope, version or identifier when applicable,
   destination, and expected published result.
3. Assemble the release package and preflight evidence without publishing it.
4. Run the Verification Workflow and present its findings with the proposed release
   for HITL authorization.
5. Release only to the authorized destination. Record the result in the project
   validation evidence. Update a release index only where the target maintains one;
   preserve knowledge-report and topic tables.

## Constraints

- Do not publish, deploy, tag, or otherwise release without explicit HITL
  authorization for the identified destination.
- Keep local-only projects local; do not infer a remote destination.

## Verification Workflow


1. Read the proposed release scope, configured destination, project validation
   record, documentation, project index, and release package evidence.
2. Confirm that the destination is configured and that release contents align
   with the approved project state and release profile.
3. Read the configured project QA report in assets/docs/ produced by project-verify and confirm
   its assessed baseline matches the proposed release, with all required checks
   passed and required human review recorded. If missing/stale, invoke
   project-verify before continuing; a basic maintenance pass is insufficient.
   Check that required validation, verification, documentation, and public
   README evidence are complete when applicable.
   Where an approved source baseline is required, assess the recorded source
   revision, expected packages and approved customizations against the release
   contents. Missing evidence stays pending; do not infer a pass from a catalog.
4. Record assessment evidence in the applicable existing review rows and
   pending actions of the project validation record, following its approved format.
5. Present the release recommendation, failures, and pending decisions for
   HITL authorization. Never authorize or execute a release.

## Verification Rules

- Treat an absent destination, incomplete required evidence, or mismatch with
  the approved release profile as `FAILED`.
- Use this record format for every finding:

```text
- Check name [PASSED|FAILED|PENDING] -- evidence or required next action.
```
