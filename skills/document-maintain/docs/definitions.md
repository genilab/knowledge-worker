# document-maintain Definitions

## Purpose

Maintain the smallest useful set of project documentation needed to operate,
verify, and release a project.

## Operation

`Maintain documentation {project}` determines the required documentation from
approved configuration and release profile, creates or revises only that set,
and presents it for HITL review. It delegates an applicable public README to
`readme-maintain` and supplies approved evidence to project validation.

Python is justified for reproducible guide integrity, discovery, phrase checks and portable installation. The scripts use the standard library. Unit tests cover prose boundaries, source files, integrity failures and repeat installation.

## Requirements

- **Format:** SKILL.md names the package and describes when to use it.
- **Guidelines:** The instructions identify the skill's scope and expected result.
- **Structure:** The package includes its instructions, definitions and validation record, with a working catalog entry.
- **Operation:** Identify the owning project controls and specify where requirement and skill alignment evidence belongs.
- **Operation:** Supply the portable layout rules, checker and regression tests to descendants. Python is justified for repeatable checks against the local controls, declared folders and active routes.
