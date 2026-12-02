# Knowledge-worker Validation

## Pending Actions

- Confirm the folder structure, project definitions and requirements, requirement alignment, skill alignment, AGENTS.md and the public README.

## Latest Automated Validation

**2026-12-02. Operational asset layout checks passed.** Project layout v2 accepted the baseline and rejected root-level knowledge and report folders and undeclared asset groups. In an isolated checkout, a layout migration fixture moved topic, source and report files into `assets/`. Both master-index links and the report citation resolved after the move. All 103 local links in 58 tracked Markdown files resolved with exact filename case.

The layout, writing and skill catalog checks passed on Python 3.15.2. Project writing standard v1 checked 57 files with zero warnings or baseline errors. All 23 tests passed. The [requirements register](requirements.md) retains the earlier functional evidence for topic creation, registration, search, reporting and clone initialization.

## Validation Status

| Element | Evidence / attention required | Automated Validation | Human Validation |
| --- | --- | --- | --- |
| Folder structure | Project layout v2 checks the declared operational asset groups, project controls and 14 flat skill packages. | PASS | PENDING |
| Project definitions and requirements | The four-field configuration header and the titles of all three project controls agree. Local layout and documentation checks cover R20 and R21. | PASS | PENDING |
| Requirement alignment | [Requirements register](requirements.md). 20 PASS, 0 FAILED, 0 PENDING, 0 N/A. | PASS | PENDING |
| Skill alignment | [Skills index](../../skills/INDEX.md). 14 PASS, 0 FAILED, 0 PENDING, 0 N/A against package criteria. The earlier approval covered the 12-package catalog. | PASS | PENDING |
| Master index (INDEX.md) | Both empty tables match the baseline inventory. The migration fixture verified topic and report links in both tables. The previously approved root index is unchanged. | PASS | PASS |
| AGENTS.md | The dispatcher routes to cataloged skills. The entry point declares the asset layout and links the project controls, layout standard and writing guide. | PASS | PENDING |
| README.md | The introduction describes the Markdown knowledge base and explains the conceptual image. The documented actions identify the new topic and report destinations. The earlier approval covered a previous README. | PASS | PENDING |
| Infographics | The previously approved [three-panel image](../diagrams/knowledge-worker-two-loop-architecture-v2.png) is unchanged. Visual inspection confirmed the four-stage cycle, human review and legible panel headings. | PASS | PASS |
