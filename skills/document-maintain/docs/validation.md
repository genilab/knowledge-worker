# document-maintain Validation

- Definition format [PASSED] -- `definitions.md` contains only Purpose,
  Operation, and Requirements in the required order.
- Agent Skills format [PASSED] -- `SKILL.md` contains package-matching
  frontmatter and one bounded workflow.
- Minimal documentation [PASSED] -- The workflow selects documentation from the
  configured operational and release needs rather than a fixed document set.
- README delegation [PASSED] -- The workflow delegates an applicable public
  README to `readme-maintain`.
- QA ownership [PASSED] -- Workflow step 5 routes full-project evidence to project-verify and preserves its project assets/core/validation.md; documentation maintenance does not regenerate the QA assessment.
- Documentation ownership [PASSED] -- Workflow step 1 writes project controls to the owning project assets/core/; missing project access blocks writes and skill-package docs remain with their skills. Static inspection.

- Current package alignment [PASSED] -- Package files, name, trigger and catalog links checked. The documentation workflow locates the three project controls and routes skill evidence to the index.
- Format [PASSED] -- Frontmatter, heading and ordered definition criteria pass structural checks.
- Guidelines [PASSED] -- Instructions bound documentation ownership and preserve existing evidence.
- Structure [PASSED] -- Required package files and one catalog entry are present.
- Operation [PASSED] -- The workflow identifies project controls, requirement evidence and skill-alignment routing; assessment is instruction-level.
- Master-index scope [PASSED] -- Instructions exclude project controls from knowledge-report tables where that index structure is configured.
- Code validation [PASSED] -- Writing tests exercise quoted text, fenced code, retained sources, guide drift, missing links and repeat installation.
- Layout inheritance [PASSED] -- Project layout v2 checks declared asset groups and rejects root-level operational folders. Regression tests cover the report move, custom asset groups, misplaced controls, nested packages, invalid routes, mismatched project names, external control files and guide drift. Writing tests preserve source exclusions in both layouts.
