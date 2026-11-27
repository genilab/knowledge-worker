# release-maintain Definitions

## Purpose

Prepare and execute a project release only after its configured destination,
release contents, validation evidence, and HITL authorization are clear.

## Operation

`Maintain release {project}` reads the configured release profile and prepares
a specific release package and preflight evidence. It runs the internal Verification Workflow
before requesting HITL authorization. After authorization, it executes only the
approved destination and records the result in project control information.

This skill is instruction-only because release targets and authorization depend
on project configuration and human judgment.

## Requirements

- **Format:** SKILL.md names the package and describes when to use it.
- **Guidelines:** The instructions identify the skill's scope and expected result.
- **Structure:** The package includes its instructions, definitions and validation record, with a working catalog entry.
- **Operation:** Identify release scope, destination, readiness evidence and authorization before execution.
