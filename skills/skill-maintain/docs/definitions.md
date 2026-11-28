# skill-maintain Definitions

## Purpose

Create and maintain skills through a minimal,
human-controlled lifecycle. The skill ensures that each maintained skill is
understandable, structured, validated against its own requirements, and shared
only with human approval.

## Operation

The authoritative cycle is Define → Requirements → Implement → Validate →
Verify → Release.

`Create skill {name}` starts this workflow; in the flat skills directory. It begins with HITL definition of the skill.
Define establishes the intention, purpose, trigger, users, inputs, outputs,
boundary, target result, and scope. Requirements establish the
minimum capability and constraint set. Implement creates or revises the skill
package. Validate assesses every requirement against the `SKILL.md`, code, and
supporting files through the internal Verification Workflow. `skill-maintain` creates or
updates `docs/validation.md`; the verification stage records the findings. Index invokes `skill-index` after validation to update
`skills/INDEX.md`. Verify checks that the definition, implementation,
validation evidence, and index entry align. Release presents the verified
package for HITL approval before a skill is shared.

Python is justified only for the inherited deterministic package-check utility,
which checks metadata, required files, catalog membership and evidence links. Regression fixtures exercise malformed metadata and missing, stale or duplicate catalog entries.
Creation and semantic requirement assessment remain instruction-based.

## Requirements

- **Format:** SKILL.md names the package and describes when to use it.
- **Guidelines:** The instructions identify the skill's scope and expected result.
- **Structure:** The package includes its instructions, definitions and validation record, with a working catalog entry.
- **Operation:** Specify how to assess the package against its requirements, record findings and refresh the catalog.
