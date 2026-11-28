# Infographic Guidelines

## Content and composition

Use diagram-only presentation by default. Keep project identity and the
communication purpose in the surrounding document, alt text or brief. Derive the diagram
from current project evidence. Use short action labels for steps and concrete
nouns for inputs and assets. Show a cycle's return edge only with a meaningful
feedback interpretation; flag missing definitions rather than inventing them.
Distinguish generated outputs from elements that are continuously maintained.
Keep supporting detail outside dense visual areas.

Use consistent type sizes, line weights, spacing and icon style. Use a restrained
palette with sufficient contrast; never make color the sole carrier of meaning.
Keep arrows clear of labels. Use numbered steps when order is otherwise unclear.
Avoid crossing connectors and reduce detail before shrinking text. Include
descriptive alt text or a nearby text equivalent. Inspect at the actual README,
slide or document display size, not only at full resolution.

## Files and integration

Store infographics for every project under that project's `assets/diagrams/`.
Keep editable source and rendered export together when both exist, with a shared
descriptive stem, such as `project-cycle.mmd` and `project-cycle.svg`, or
`two-loop-architecture.svg` and a necessary PNG export. Use stable lowercase
hyphenated names; update references when renaming. Avoid timestamped copies and
redundant variants. Do not put final project diagrams inside a skill package.

For a new exact diagram, retain its editable source. For a supplied raster-only
reference or generated image, keep the original and a concise reproducible brief
when useful; never call a raster file editable vector source. If an image tool
returns an automatically stored result, create a project copy only as needed to
satisfy this directory convention. Never claim the file was placed there without
confirming the actual write. Preserve the supplied reference until the revised
diagram has been reviewed. During migration, update all known in-scope embeds.

Root README example:
`![Project inputs, operating cycle and maintained assets](assets/diagrams/project-cycle.svg)`.
Resolve links relative to the containing document for nested documentation.
Record template ID, source evidence, changes and validation in the existing
project control records; use a small co-located brief only if those records do
not exist. Template specifications remain with the skill.

## Rule precedence and checking

Apply current explicit user direction, then applicable project requirements,
then the selected template and common defaults. If a requested visual would
misstate the evidence, explain the discrepancy and mark proposed behavior.
Do not let a newly supplied style example silently override storage rules or
unrelated layouts. Preserve one-loop's three zones when adapting style.

Check content, cycle order, feedback direction, asset lifecycle labels,
template placement, text legibility, clipping, contrast, alt text and links.
Separate source-level checks from rendered inspection and human approval in
the evidence. Structural conformance alone cannot pass visual validation.

## Shared presentation default

Render only the diagram. Omit an overall title, subtitle and footer, including
explanatory bottom strips. Use rounded outlined panels with high-contrast filled
heading bars, bold labels, consistent friendly outlined icons, pale body cards,
clear arrows and navy, teal and warm accents, adapted to the target's branding.
Keep comfortable margins without reserving title/footer bands. Never remove
cycle stages, governance conditions or meaningful connectors to simplify style.
Place essential conditions next to the relevant node or in the accompanying
text equivalent rather than restoring a footer.

This default applies to one-loop and double-loop views. Explicit user requests
can add a title or footer to an individual deliverable; record that override.
It does not remove titles, subtitles or badges from the surrounding README.
The approved reference uses three panels and filled heading bars, with no overall
title or footer. Its icons are illustrative: do not infer a database, topic
relationship, runtime or capability; derive target content from evidence.

## Reusable generation and revision guidance

Generation brief: Render a diagram-only {template} view for {project}. Use
{evidenced_content_map}, {ordered_cycles} and {directed_relationships}. Follow
{layout_contract}. Use high-contrast filled panel headings, consistent icons,
clear arrows and pale body cards. Omit overall title, subtitle and footer text.
Preserve essential controls in node labels or
the text equivalent. Save the result and available source or reproduction brief
under the project's assets/diagrams/.

Revision brief: Preserve the existing {content_map}, cycle order, connectors,
asset lifecycle distinctions and icons. Remove the overall title, subtitle and
footer text/strips. Retain or add high-contrast filled panel heading bars, body
cards and central purpose callouts. Reflow
spacing for a diagram-only composition. Do not add or remove operational steps.

Check the output against the complete prompt and its explicit exceptions.
For a broad style correction, update this common rule, each affected template,
its prompt, selection guidance and validation together. Keep obsolete source
styling clearly marked as historical observation.
