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
   README; otherwise mark this work N/A.
2. Read the approved project intention, configuration, cycle, requirements,
   and current implementation evidence.
3. Define the project banner configuration with the human. Start with the
   standard banner sequence below, omit only a banner that is genuinely not
   meaningful, and place project-specific additions after the standard set.
4. Draft or revise the README using the required format below. Plan the
   smallest useful operations and scenario examples with the human.
   Select an available infographic capability from the project skills index
   when maintaining the overview. Follow its applicable template; otherwise
   use inputs/instructions on the left, the project cycle in the middle and
   maintained/generated elements on the right. Save all infographic files and
   editable sources in the target project’s `assets/diagrams/`, and embed them
   with document-relative paths and descriptive alt text. Default to diagram-only
   visuals: plain section headings; no overall title/subtitle, filled heading
   bars or footer text unless requested. Keep the README’s own title and
   surrounding sections; this presentation rule applies inside the image.
5. Present the README and infographic for HITL review; correct any unsupported
   claim.
6. Run the Verification Workflow on the resulting README before reporting it
   ready for publication; include findings in the next project-verification gate.

## README Format

1. **Title** — the project name.
2. **One-line definition** — a concise statement of what the project is and
   its primary result.
3. **Infographics** — embed the project overview from the project's
   `assets/diagrams/` using its actual filename and descriptive alt text.
   Include its operating cycle when that improves understanding.
4. **Banners** — compact, readable project indicators in this standard order:
   status; release profile; version; implementation type; number of active
   skills or operations; verification state. Omit an indicator only when it is
   not meaningful. Define any project-specific banners during README planning
   and append them after the standard sequence.
5. **Overview** — derived from the approved intention. Include **Why do we
   need this?** as a subsection.
6. **Getting Started** — how to initiate the project and the concrete result
   that the first action creates.
7. **Operations** — the basic actions and expected results. Plan only the
   examples needed to explain real use.
8. **Folder Structure** — the project folders and what each contains.
9. **Examples** — optional. Ask the human whether examples are needed. When
   included, use scenario-validation evidence and present each as **Need →
   Command → Result**.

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
3. Check that the README follows the required order: title, one-line
   definition, infographic, banners, overview with Why do we need this?,
   getting started, operations, folder structure, and optional examples.
4. Check that the baseline banner sequence is status; release profile; version;
   implementation type; active skills or operations count; verification state.
   Confirm that omissions are justified and project-specific banners follow the
   baseline.
5. Check that the README accurately states its purpose, rationale, cycle,
   status, getting-started guidance, operations, links, and public-release
   boundaries. Check that optional examples use Need → Command → Result and
   scenario-validation evidence.
6. Check that the infographic represents the approved cycle and contains no
   unsupported, private, or misleading content. Check the selected template’s
   layout and arrow semantics. Check diagram-only presentation: plain headings,
   no overall title/subtitle, filled heading bars or footer text unless requested.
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
