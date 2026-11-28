# TeamK project layout v1

Every project derived from TeamK carries these rules, including projects created
from another child. Resolve paths from the project's own root. A fresh clone
must contain its instructions, acceptance criteria and validation procedures.

| Location | Required contents and ownership |
| --- | --- |
| `AGENTS.md` | Project purpose, links to the three project controls and the skills catalog, operating cycle and action dispatcher. Each action routes to a cataloged skill or to the catalog for task-dependent selection. |
| `INDEX.md` | The project's master index. Its entries reflect the project's actual inventory. |
| `assets/docs/definitions.md` | Project identity, source-only skills, release profile and GitHub destination in the four-field header. Describe the purpose, cycle, parent baseline and any domain folders in the body. |
| `assets/docs/requirements.md` | One register with stable requirement IDs, an observable check and a status with evidence for each row. Include a requirement for this layout and its inheritance. |
| `assets/docs/validation.md` | One project assessment with Pending Actions, Latest Automated Validation and Validation Status in that order. Keep automated results and human review in separate columns. |
| `skills/INDEX.md` | One entry per active package with links to its instructions and validation evidence. |
| `skills/{name}/` | Each active package owns its SKILL.md, docs/definitions.md and docs/validation.md. Put supporting Markdown guides in docs/, executable checks in code/ and their tests in code/tests/. |
| `assets/diagrams/` | Project diagrams, their sources and supporting briefs. Public projects ship a root README.md and a project infographic. Assess existing or requested artifacts for other profiles. |

## Extensions

Keep project guides and controls in assets/docs/ and skill documentation with
its owner. The root holds AGENTS.md, INDEX.md, an applicable README.md and
repository-wide license, contributor, conduct, security or change records. List each additional visible top-level folder under **Project folders**
in project definitions. Use one bullet per folder, beginning with its name in
backticks and a trailing slash, then explain its contents. A domain folder can
be created on first use. Runtime metadata and hidden tool configuration do
not need entries. Place navigation in the master index, the catalog or the
domain records named in definitions. Keep a single authoritative copy of each
project control. A child's domain schema may add records and workflows while
retaining the common locations, review records and skill routes.

## Applying the rules to descendants

Start at the immediate parent. Merge the portable document-maintain files and
the GitHub check into each child. Carry over this guide, its checker and tests
without changing them. Keep domain additions in the child's definitions or
supplement. Preserve its independently owned skills, data and Git history.
Record the parent and layout version in the child's definitions. Give the
child its own requirements row and validate it from its own root. Repeat at
each generation. A local-only working copy carries the same controls.

Run `python3 -B skills/document-maintain/code/validate_layout.py` and the writing
and catalog checks. During a cascade, pass `--baseline PATH` to the layout
checker to compare the portable files with the immediate parent. Run the
project's domain checks and inspect the master index against its records.
Correct failures and rerun the checks before recording the result. A successful
automated run supplies evidence for human review.
