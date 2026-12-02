# Project layout v2

Resolve paths from the project's own root. A fresh clone
must contain its instructions, acceptance criteria and validation procedures.

| Location | Required contents and ownership |
| --- | --- |
| `AGENTS.md` | Project purpose, links to the three project controls and the skills catalog, operating cycle and action dispatcher. Each action routes to a cataloged skill or to the catalog for task-dependent selection. |
| `INDEX.md` | The project's master index. Its entries reflect the project's actual inventory. |
| `assets/` | Groups of files the project maintains or generates during operations. Give each group its own directory. |
| `assets/core/definitions.md` | Project identity, source-only skills, release profile and GitHub destination in the four-field header. Describe the purpose, cycle, layout version and asset groups in the body. |
| `assets/core/requirements.md` | One register with stable requirement IDs, an observable check and a status with evidence for each row. Include a requirement for this layout and its inheritance. |
| `assets/core/validation.md` | One project assessment with Pending Actions, Latest Automated Validation and Validation Status in that order. Keep automated results and human review in separate columns. |
| `skills/INDEX.md` | One entry per active package with links to its instructions and validation evidence. |
| `skills/{name}/` | Each active package owns its SKILL.md, docs/definitions.md and docs/validation.md. Put supporting Markdown guides in docs/, executable checks in code/ and their tests in code/tests/. |
| `assets/diagrams/` | Project diagrams, their sources and supporting briefs. Public projects ship a root README.md and a project infographic. Assess existing or requested artifacts for other profiles. |

## Extensions

Keep documentation for core components and the three project controls in `assets/core/`.
Create operational directories under `assets/{group}/`. For example, a knowledge
project uses `assets/knowledge/` for topic and source records and `assets/reports/`
for reports. List each additional asset group under **Project folders** in the
definitions. Use one bullet per group, beginning with its project-relative path
in backticks and a trailing slash. Create the directory on first use. An empty
group needs no placeholder.

The root holds AGENTS.md, INDEX.md, an applicable README.md and repository-wide
license, contributor, conduct, security or change records. Declare any additional
root directories needed for implementation or tooling in **Project folders**
using the same path format. Each skill keeps its supporting documents under
`skills/{name}/docs/`. Runtime metadata and hidden tool configuration need no
entries. Place navigation in the master index, the catalog or the records named
in definitions. Keep a single authoritative copy of each project control.

## Initializing and checking a project

Initialize the clone using its bundled guides, skills, tests and CI configuration.
Use the configured project name in the titles of AGENTS.md and the three project controls. Use the package name in each skill’s definitions and validation records. Adapt the cycle and routes
to the installed skills. Record the layout version and asset groups in the
project definitions and check them against the requirements. Preserve local
customizations, data and history. Source references in knowledge records retain
their original attribution.

For an authorized layout migration, map each existing root-level asset group to
its destination under `assets/`. Check for path conflicts and inventory index
entries, citations and other local references before moving files. Stop on a
conflict and preserve both copies. Keep IDs, contents and provenance. Recalculate
affected links from their containing files and update project-relative source
paths only for originals that moved. Verify the destination inventory and links
before treating the move as complete.

Run `python3 -B skills/document-maintain/code/validate_layout.py` and the writing
and catalog checks. For an explicitly requested comparison with another checkout, the layout
checker accepts an optional `--baseline PATH`. Run the
project's domain checks and inspect the master index against its records.
Correct failures and rerun the checks before recording the result. A successful
automated run supplies evidence for human review.
