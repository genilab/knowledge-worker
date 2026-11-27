---
name: infographics-maintain
description: Create or revise project infographics, select one-loop or double-loop templates, and learn reusable guidelines from supplied examples and feedback. Use for infographic maintenance or template assimilation; keep cycle design, README composition and publication with their owning workflows.
---

# Maintain Infographics

Use `Maintain infographic {project} [using {template}]` to create or revise a
diagram. Use `Learn infographic template from {reference}` to incorporate an
example, guideline or correction. Resolve project paths from its configured
root. This portable package may be transferred as part of the approved reusable baseline.

## Resources

- Read [guidelines](docs/guidelines.md) for common layout, evidence and storage rules.
- Read the [template catalog](docs/templates.md) to select a purpose and layout.
- Read [one-loop](docs/one-loop.md) for inputs/instructions, a central project
  cycle, and maintained/generated elements on the right.
- Read [double-loop](docs/double-loop.md) for interacting operational and
  stewardship cycles.
- Read [definitions](docs/definitions.md) for requirements and
  [validation](docs/validation.md) for current evidence and limitations.

## Maintain workflow

1. **Define.** Read the project's approved intention, cycle, requirements,
   evidence and existing diagrams. Identify audience, purpose and delivery
   surface. Reuse decisions already supplied by the user. Ask only for missing
   information that materially changes the model; label unsupported content
   as proposed instead of inventing project capabilities.
2. **Select.** Choose one-loop for a single project cycle with inputs and
   assets; choose double-loop when two evidenced cycles interact. Honor an
   explicitly selected template. Apply the shared diagram-only presentation:
   plain section headings; no overall title, subtitle, filled heading bars or
   footer text. Add those elements only when the user specifically requests
   them. Distinguish presentation changes from topology changes. Do not add a stewardship cycle solely to fill
   a design. For another purpose, use the learning workflow below.
3. **Map.** Build a concise content map of labels, cycle steps in order,
   directed edges, maintained/generated elements, and evidence sources. For
   double-loop, include both feedback directions and each loop's purpose.
   Present the map for review when the operating model is unresolved; an
   established user instruction authorizes the corresponding implementation.
4. **Render.** Apply the selected template and common guidelines. Save all
   infographic deliverables and available editable sources beneath the target
   project's `assets/diagrams/`. Use precise diagram tooling for exact nodes,
   arrows and labels; use an available image-generation tool for requested
   illustrative image creation/editing. Preserve an existing approved source
   when revising and avoid creating duplicate format variants without need.
5. **Check.** Compare every node and relationship to the map, inspect the
   rendered result at its intended size, and check text, arrows, contrast,
   clipping, paths and links. Explicitly check the absence of overall titles,
   subtitles, filled heading bars and footers unless requested. Keep essential
   conditions beside the relevant node or in the text equivalent. Check one-loop zone placement or double-loop
   independence and coupling. If rendering or inspection is unavailable,
   explicitly leave visual validation PENDING. Fix observed defects.
6. **Integrate.** Update in-scope document embeds using relative links to
   `assets/diagrams/`, plus descriptive alt text. Keep whole-README composition
   and validation with `readme-maintain`. Record artifact
   findings in the project validation dashboard using PASS, FAILED or PENDING
   independently for automated and human validation, with evidence and attention
   required. Do not create a parallel activity log.
7. **Review.** Present the result and unresolved findings. Publication,
   release and cross-project skill distribution follow their owning controls;
   maintaining an infographic does not authorize any of them.

## Learn workflow

1. Inspect the supplied reference itself. Transcribe its visible hierarchy,
   layout zones, cycle order, arrow meanings, captions, style and footer.
   Separate what is visible from interpretation; ask about ambiguous semantics
   only when needed. A reference image illustrates a model, not proof that a
   project's implementation matches it.
2. Extract reusable rules and replace project-specific names with slots.
   Classify each rule as common, purpose-specific, template-specific or a
   project override. When the user asks to adopt a correction as general
   guidance, update the common default and all affected template specifications,
   reproduction prompts, action mappings and validation checks together. Do not
   leave older prompt instructions that would recreate the rejected styling.
   Apply purpose-specific rules across every matching layout;
   keep them in a scoped catalog note or shared purpose profile rather than
   burying them in one template. Do not promote a project-only preference to
   a purpose-wide default without evidence of that intended scope. Retain attribution in the owning project's control record
   with a resolvable source reference when available.
3. Reconcile against existing templates. Current explicit user instructions
   take precedence; retain compatible common rules. Keep a stylistic example
   local to its template instead of silently changing all infographic types.
   If arrows conflict with captions, preserve the observation and explain the
   semantic normalization in the template's adaptation notes.
4. Update the smallest relevant guideline or template file and its catalog
   entry. Record purpose, required content slots, composition, arrow semantics,
   style, exclusions, provenance pointer and acceptance checks. Add a new
   template only for a materially different communication purpose or layout.
5. Exercise the revised template against the reference and one distinct
   project example. Check that the generic model survives label changes and
   that other templates retain their contracts. Record performed checks and
   limits through `skill-maintain`; refresh `skills/INDEX.md` through
   `skill-index` when discovery or routing changes.
6. Save authorized reusable learning in the package; keep project-specific
   adaptations with the target project. Present the incorporated rules and
   remaining decisions. Do not claim that unstored conversation feedback has
   become a persistent template or that a draft was human-approved.
