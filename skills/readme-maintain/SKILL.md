---
name: readme-maintain
description: Create, revise and verify README content, links, banners and infographics against project requirements. Author only for public projects or direct requests; assess any existing README without rewriting it.
---

# Maintain README

Use for `Maintain README {project}`.

## Modes

Creation and revision run the build workflow, consistency checks and the
Verification Workflow below. `Validate readme {name}` and
`Verify readme {name}` run only the Verification Workflow: inspect the
implementation, assess every applicable requirement, record evidence and
report gaps. Do not silently repair implementation, activate or release it.
Updating the existing validation record and status/index is allowed; findings
do not constitute human approval. Resolve failed checks before advancement.
This skill owns both maintenance and assessment; do not invoke itself as a
separate validation skill or restart its build workflow from verification.

## Build Workflow

1. Confirm that the project is public or that the human directly requested a
   README; otherwise mark this work N/A. This applies to the project-root
   README. Create a nested README only when the user explicitly requests one;
   existing nested READMEs may still be assessed when in scope.
2. Read the approved project intention, configuration, cycle, requirements,
   and current implementation evidence.
3. Determine applicable banner values from project evidence. Use the standard
   sequence below; omit a category when it is inapplicable or unconfirmed.
   Never infer a Python support version or license from a badge.
4. Draft or revise the README using the required format below. Use the target's
   own purpose, cycle, setup, actual actions and evidence; do not copy the
   reference project's identity or unsupported capabilities. Derive action names from the local dispatcher and verify required setup paths in this checkout.
   Select an available infographic capability from the project skills index
   when maintaining the overview. Follow its applicable template; otherwise
   use inputs/instructions on the left, the project cycle in the middle and
   maintained/generated elements on the right. Save all infographic files and
   editable sources in the target project’s `assets/diagrams/`, and embed them
   with document-relative paths and descriptive alt text. Default to diagram-only
   visuals: filled high-contrast panel headings; no overall title/subtitle or
   footer text unless requested. Keep the README’s own title and
   surrounding sections; this presentation rule applies inside the image.
5. Present the README and infographic for HITL review; correct any unsupported
   claim.
6. Run the Verification Workflow on the resulting README before reporting it
   ready for publication; include findings in the next project-verification gate.

## README Format

1. **Title** — the project name, centered in a GitHub-compatible top-level
   heading (`<h1 align="center">…</h1>`).
2. **One-line definition** — a centered catchphrase, aligned with the project's
   confirmed repository description when available.
3. **Infographics** — embed the project overview from the project's
   `assets/diagrams/` using its actual filename and descriptive alt text.
   Include its operating cycle when that improves understanding.
4. **Banners** — immediately below the infographic, center applicable indicators
   in this order: Agent Skills, Python version, skill count, license. Derive
   values from the target's implementation, declared or verified Python version
   (label its scope accurately), current skill count, and actual license. Do not
   copy example values or imply a license without evidence.
5. **Overview** — describe the project's intention and purpose, then introduce
   its ordered operating cycle as centered stages and arrows. Include **Why do
   we need this?** with concise benefits and features as bullets.
6. **Getting started** — lead with a clone command using the actual source URL and a concrete target folder, followed by `cd` into that folder. Identify the kind of agent to open and the initialization request. Describe what the person brings, what the agent proposes, and how they choose a first topic or task together. Use the target’s actual first action for supplying material.
   - **Saving your copy** — describe optional private or public GitHub hosting. Show the shell commands to create or connect the reader’s repository, inspect the remotes, stage selected files, review the diff, commit and push to their own destination. Explain placeholders and distinguish one-time setup from later saves. Preserve access to the original source.
   - **Keeping it up to date** — use one or two sentences naming the supported update request and what it refreshes or preserves. Take the request from the target dispatcher. If there is no documented update procedure, say so briefly.
7. **Available actions** — list actual user-invoked actions and their results;
   distinguish agent requests from shell commands. Do not present planned or
   blocked capabilities as working. Include examples only when requested and
   supported by evidence.

Do not add a folder-structure section or separate limitations section by
default. Explain material limitations where needed for user decisions; keep
detailed findings in project validation records.

## Infographic references

1. Inspect the target project's `assets/diagrams/` and reuse the relevant,
   current approved infographic. Generate or revise it only when missing,
   outdated or requested; do not create another copy solely for the README.
2. Embed the rendered image, not its generation brief or editable source.
   A root README uses `assets/diagrams/{actual-filename}`. A nested README
   computes the relative path from its own directory to that same asset.
3. Use normal Markdown image syntax and the exact filename, extension and case.
   For example, if `project-cycle.png` exists in that directory:

   ```markdown
   ![Project inputs, operating cycle and maintained assets](assets/diagrams/project-cycle.png)
   ```

   A README directly under `docs/` uses `../assets/diagrams/project-cycle.png`.
   These filenames are illustrative; select an existing file rather than
   copying an example path blindly.
4. Replace stale infographic embeds that point elsewhere. Do not use temporary
   workspace paths, chat attachment URLs, data URLs or separate README image
   copies. Preserve the source asset and update all affected in-scope embeds
   when moving or renaming an infographic.
5. Resolve the final link from the README's directory, confirm it points to
   the actual image beneath the project's `assets/diagrams/`, and ensure the
   image is included with the README in the repository or release package.
   If the asset is unavailable, report the missing dependency; do not insert
   a broken reference or declare the README ready.

## Constraints

- Do not create or revise a README for a private or local project unless the
  human explicitly asks.
- Keep the README factual, concise, and aligned with approved project evidence.
- Keep the standard banner sequence stable; configure additional
  project-specific banners rather than changing the baseline.

## Verification Workflow


1. Confirm that the project is public, the human requested README validation,
   or an existing README is in scope for project verification. Otherwise record
   the assessment as not applicable; do not create a README to perform a check.
2. Read the approved project definitions, requirements, validation record,
   operating cycle, release configuration, README, and infographic.
3. Check the required order: centered title and catchphrase, infographic,
   centered banners, overview with centered cycle and Why do we need this?
   benefits, getting started, and available actions. Do not require a folder
   structure or separate limitations section. Verify that the clone and cd paths agree, initialization describes the human’s decisions, saving is optional, and the update instructions resolve to an implemented workflow. Check that the saving subsection includes runnable Git commands with a personal push destination and that the update summary fits in one or two sentences.
4. Check the applicable banner order: Agent Skills, Python version, skill count,
   license. Verify each value and its scope against target evidence; unconfirmed
   values must not be presented as fact.
5. Check that the README accurately states its purpose, rationale, cycle,
   status, getting-started guidance, operations, links, and public-release
   boundaries. Check that optional examples use Need → Command → Result and
   scenario-validation evidence.
6. Check that the infographic represents the approved cycle and contains no
   unsupported, private, or misleading content. Check the selected template’s
   layout and arrow semantics. Check diagram-only presentation: high-contrast
   panel headings, no overall title/subtitle or footer text unless requested.
   Do not apply these image rules to the README’s own headings. Confirm all infographic files and editable
   sources are beneath the target project’s `assets/diagrams/`, embeds resolve
   relative to their document, and alt text describes the view. Inspect the
   rendering at its intended display size; mark unavailable visual checks PENDING.
   Apply the infographic-reference checks below to each infographic embed.
7. Record readable evidence in the project's `validation.md` and present the
   result for HITL review. Do not publish or approve a README by itself.

## Infographic-reference checks

- Inspect Markdown inline and reference-style image embeds, and HTML image
  sources when present. Apply these checks to infographics; badges and unrelated
  external images retain their own rules.
- Resolve each infographic path from the README's directory. Confirm that the
  resolved file exists beneath the target project's `assets/diagrams/`, with
  exact filename case and extension. A root README normally uses
  `assets/diagrams/{actual-filename}`; a README directly under `docs/` uses
  `../assets/diagrams/{actual-filename}`.
- Confirm the destination is the intended current rendered image, not an
  editable source, generation brief, stale duplicate or placeholder. Check
  meaningful alt text and inclusion of the image in the repository/release
  alongside the README.
- Mark missing files, paths outside that directory, temporary/absolute workspace
  paths, chat attachment URLs, data URLs and stale references FAILED with the
  affected README and link. If source access prevents verification, mark the
  check PENDING and name the missing evidence. Do not rewrite during validation;
  route corrections to `readme-maintain`.

## Verification Rules

- Check existing READMEs during project verification; do not require an absent
  README for private or local projects without a direct human request.
- Use this record format for every finding:

```text
- Check name [PASSED|FAILED|PENDING] -- evidence or required next action.
```
