"""Check the project layout from an independent project root."""
import argparse
import hashlib
from pathlib import Path
import re

from inherit_writing import FILES

ROOT = Path(__file__).resolve().parents[3]
GUIDE = "skills/document-maintain/docs/project-layout.md"
LAYOUT = "Project layout v2"
GUIDE_DIGEST = "f6b6acbb84da87964914b343118476afa26d58fa6489a343f815afb0482429ad"
CONTROLS = [f"assets/core/{name}.md" for name in ("definitions", "requirements", "validation")]
AGENT_SECTIONS = ["## Operations", "### Operating cycle", "### Action dispatcher"]
QA_SECTIONS = ["## Pending Actions", "## Latest Automated Validation", "## Validation Status"]
ROOT_DOCUMENTS = {"AGENTS.md", "INDEX.md", "README.md", "LICENSE.md", "CONTRIBUTING.md",
                  "CODE_OF_CONDUCT.md", "SECURITY.md", "CHANGELOG.md"}
DISPATCH = ["Cycle", "Subcycle", "Action", "Workflow", "Owning skills"]


def check_table(body, columns, location, errors):
    tables = []
    current = []
    for line in body.splitlines() + [""]:
        if line.strip().startswith("|"):
            current.append([cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))])
        elif current:
            if current[0] == columns:
                tables.append(current)
            current = []
    if len(tables) != 1 or len(tables[0]) < 3:
        errors.append(f"{location}: expected one populated table with columns {columns}")
        return []
    if len(tables[0][1]) != len(columns) or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in tables[0][1]):
        errors.append(f"{location}: invalid table delimiter")
    rows = tables[0][2:]
    if any(len(row) != len(columns) or not all(row) for row in rows):
        errors.append(f"{location}: incomplete table row")
        return []
    return rows


def ordered_sections(body, headings):
    actual = [line for line in body.splitlines() if line in headings]
    return actual == headings


def check_profile(root, definitions, read, errors):
    header = re.match(r"\A---\n(.*?)\n---\n", definitions, re.S)
    fields = re.findall(r"^([^\s#][^:\n]*):", header[1], re.M) if header else []
    if fields != ["project", "source_only_skills", "release_profile", "project_github"]:
        errors.append(f"{CONTROLS[0]}: invalid or unordered configuration fields")
    config = dict(re.findall(r"^(\w+):[ \t]*(.*)$", header[1], re.M)) if header else {}
    profile = config.get("release_profile", "").strip().strip("'\"")
    destination = config.get("project_github", "").strip().strip("'\"")
    if profile not in {"public", "private", "local", "local-only"} or not config.get("project", "").strip():
        errors.append(f"{CONTROLS[0]}: require project identity and a recognized release profile")
    if profile in {"public", "private"} and not destination.startswith(("https://github.com/", "git@github.com:")):
        errors.append(f"{CONTROLS[0]}: require the project's GitHub destination")
    if profile in {"local", "local-only"} and destination.lower() not in {"null", "~", ""}:
        errors.append(f"{CONTROLS[0]}: local-only project must have a null destination")
    if profile == "public":
        read("README.md")
        if not any(p.suffix.lower() in {".svg", ".png", ".jpg", ".jpeg", ".webp", ".pdf"}
                   for p in (root / "assets/diagrams").glob("*") if p.is_file()):
            errors.append("assets/diagrams/: public project needs a project infographic")
    return config.get("project", "").strip().strip("'\"")


def check_folders(root, definitions, errors):
    folders = re.search(r"^## Project folders\n(.*?)(?=^## |\Z)", definitions, re.M | re.S)
    declared = set(re.findall(r"^- `((?:assets/)?[^/`\n]+)/`[^\S\n]+\S", folders[1], re.M)) if folders else set()
    root_folders = {name for name in declared if "/" not in name}
    asset_groups = {name.removeprefix("assets/") for name in declared if name.startswith("assets/")}
    asset_groups.update({"core", "diagrams"})
    operational_folders = asset_groups | {"knowledge", "reports"}
    if not folders or LAYOUT.casefold() not in definitions.casefold():
        errors.append(f"{CONTROLS[0]}: record {LAYOUT} and the Project folders section")
    for name in sorted(root_folders & operational_folders):
        errors.append(f"{CONTROLS[0]}: declare operational folder as assets/{name}/")
    for path in sorted(root.iterdir()):
        if path.name.startswith(".") or path.name == "__pycache__":
            continue
        if path.is_dir():
            if path.name in operational_folders:
                errors.append(f"{path.name}/: move operational assets to assets/{path.name}/")
            elif path.name not in {"assets", "skills"} | root_folders:
                errors.append(f"{path.name}/: undocumented project folder")
        if path.suffix.lower() == ".md" and path.name not in ROOT_DOCUMENTS:
            errors.append(f"{path.name}: move project control or guide to assets/core/")

    assets = root / "assets"
    if assets.is_symlink():
        errors.append("assets/: use a project-owned asset directory")
    elif assets.is_dir():
        for path in sorted(assets.iterdir()):
            if path.name.startswith("."):
                continue
            if not path.is_dir() or not path.resolve().is_relative_to(assets):
                errors.append(f"assets/{path.name}: use a directory within assets/")
            elif path.name not in asset_groups:
                errors.append(f"assets/{path.name}/: declare asset group in {CONTROLS[0]}")


def check_packages(root, read, errors):
    packages = {p.parent.name for p in root.glob("skills/*/SKILL.md")}
    for name in sorted(packages):
        package = root / "skills" / name
        for rel in ["SKILL.md", "docs/definitions.md", "docs/validation.md"]:
            read(f"skills/{name}/{rel}")
        for file in package.rglob("*.md"):
            rel = file.relative_to(package)
            if rel.as_posix() != "SKILL.md" and rel.parts[0] not in {"docs", "code"}:
                errors.append(f"{file.relative_to(root)}: place supporting Markdown in the package docs/")
        for file in package.rglob("*.py"):
            rel = file.relative_to(package)
            if rel.parts[0] != "code" or (file.name.startswith("test_") and rel.parts[:2] != ("code", "tests")):
                errors.append(f"{file.relative_to(root)}: use package code/ and code/tests/")
    for skill in root.glob("skills/**/SKILL.md"):
        if skill.relative_to(root).parts[:2] == ("skills", "legacy"):
            continue
        if len(skill.relative_to(root).parts) != 3:
            errors.append(f"{skill.relative_to(root)}: active packages must be direct children of skills/")
    catalog = check_table(read("skills/INDEX.md"),
                          ["Skill", "Trigger", "Short description", "Requirement alignment"],
                          "skills/INDEX.md", errors)
    entries = []
    for row in catalog:
        entry = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", row[0])
        if not entry or entry[2] != f"{entry[1]}/SKILL.md":
            errors.append(f"skills/INDEX.md: invalid package link {row[0]}")
            continue
        entries.append(entry[1])
        if f"]({entry[1]}/docs/validation.md)" not in row[3]:
            errors.append(f"skills/INDEX.md: missing evidence link for {entry[1]}")
    if sorted(entries) != sorted(packages):
        errors.append("skills/INDEX.md: entries must match the flat package inventory exactly")

    return packages


def check_project_title(path, body, project_name, errors):
    content = re.sub(r"\A---\n.*?\n---(?:\n|$)", "", body, count=1, flags=re.S)
    title = content.lstrip().partition("\n")[0].strip()
    if not project_name or not re.match(rf"^# {re.escape(project_name)}(?:$|[\s:–—])", title, re.I):
        errors.append(f"{path}: heading must identify the configured project")


def check_dispatcher(agents, packages, errors):
    if not ordered_sections(agents, AGENT_SECTIONS):
        errors.append("AGENTS.md: missing, duplicate or unordered Operations sections")
    for target in [*CONTROLS, "skills/INDEX.md", GUIDE]:
        if f"]({target})" not in agents:
            errors.append(f"AGENTS.md: missing link to {target}")
    dispatcher = agents.partition("### Action dispatcher\n")[2].split("\n## ", 1)[0]
    owners = {f"skills/{name}/SKILL.md" for name in packages} | {"skills/INDEX.md"}
    for row in check_table(dispatcher, DISPATCH, "AGENTS.md", errors):
        targets = re.findall(r"\]\(([^)]+)\)", row[-1])
        if not targets or any(target not in owners for target in targets):
            errors.append(f"AGENTS.md: unresolved skill owner for {row[2]}")


def check_records(requirements, validation, errors):
    rows = check_table(requirements, ["Requirement", "How to check it", "Status"], CONTROLS[1], errors)
    ids = []
    for item, _, status in rows:
        identifier = re.match(r"^(R\d+)\.\s+\S", item)
        if not identifier or not re.match(r"^(PASS|PENDING|FAILED|N/A)\b\s+\S", status):
            errors.append(f"{CONTROLS[1]}: invalid requirement ID or status in {item[:45]}")
        else:
            ids.append(identifier[1])
    if len(ids) != len(set(ids)) or not any(LAYOUT.casefold() in row[0].casefold() for row in rows):
        errors.append(f"{CONTROLS[1]}: require unique IDs and a project layout requirement")
    if not ordered_sections(validation, QA_SECTIONS):
        errors.append(f"{CONTROLS[2]}: missing, duplicate or unordered validation sections")
    review = validation.partition("## Validation Status\n")[2]
    review_rows = check_table(review, ["Element", "Evidence / attention required", "Automated Validation", "Human Validation"],
                CONTROLS[2], errors)

    required_rows = ["Folder structure", "Project definitions and requirements", "Requirement alignment",
                     "Skill alignment", "Master index (INDEX.md)", "AGENTS.md", "README.md", "Infographics"]
    if [row[0] for row in review_rows if row[0] in required_rows] != required_rows:
        errors.append(f"{CONTROLS[2]}: missing, repeated or unordered review items")
    if any(status not in {"PASS", "PENDING", "FAILED", "N/A"} for row in review_rows for status in row[2:]):
        errors.append(f"{CONTROLS[2]}: invalid review status")


def validate(root, baseline=None):
    root = root.resolve()
    errors = []

    def read(relative):
        file = root / relative
        if not file.resolve().is_relative_to(root):
            errors.append(f"{relative}: project control resolves outside the checkout")
            return ""
        if not file.is_file() or not file.stat().st_size:
            errors.append(f"{relative}: missing or empty")
            return ""
        return file.read_text(encoding="utf-8")

    agents = read("AGENTS.md")
    read("INDEX.md")
    guide = root / GUIDE
    if not guide.resolve().is_relative_to(root) or not guide.is_file() or hashlib.sha256(guide.read_bytes()).hexdigest() != GUIDE_DIGEST:
        errors.append(f"{GUIDE}: missing or modified {LAYOUT}")
    definitions, requirements, validation = (read(path) for path in CONTROLS)
    project_name = check_profile(root, definitions, read, errors)
    check_folders(root, definitions, errors)
    packages = check_packages(root, read, errors)
    for path, body in zip(CONTROLS, (definitions, requirements, validation), strict=True):
        check_project_title(path, body, project_name, errors)
    check_project_title("AGENTS.md", agents, project_name, errors)
    check_dispatcher(agents, packages, errors)
    check_records(requirements, validation, errors)

    if baseline:
        for rel in FILES:
            source, local = baseline / rel, root / rel
            if not source.is_file() or not local.is_file() or source.read_bytes() != local.read_bytes():
                errors.append(f"{rel}: differs from supplied baseline or file missing")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=ROOT)
    parser.add_argument("--baseline", type=Path, help="optionally compare portable files with a supplied checkout")
    args = parser.parse_args()
    problems = validate(args.project.resolve(), args.baseline)
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"{LAYOUT} passed.")
