# document-maintain Validation

- Definition format [PASSED] -- `definitions.md` contains only Purpose,
  Operation, and Requirements in the required order.
- Agent Skills format [PASSED] -- `SKILL.md` contains package-matching
  frontmatter and one bounded workflow.
- Minimal documentation [PASSED] -- The workflow selects documentation from the
  configured operational and release needs rather than a fixed document set.
- README delegation [PASSED] -- The workflow delegates an applicable public
  README to `readme-maintain`.
- QA ownership [PASSED] -- Workflow step 5 routes full-project evidence to project-verify and preserves its project assets/docs/validation.md; documentation maintenance does not regenerate the QA assessment.
- Documentation ownership [PASSED] -- Workflow step 1 writes project controls to the owning project assets/docs/; missing project access blocks writes and skill-package docs remain with their skills. Static inspection; behavioral scenario pending.

- Current package alignment [PASSED] -- Package files, name, trigger and catalog links checked. The documentation workflow locates the three project controls and routes skill evidence to the index.
