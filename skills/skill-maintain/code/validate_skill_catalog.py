#!/usr/bin/env python3
"""Validate active skill packages against the minimal skill standard."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


REQUIRED_FILES = ("SKILL.md", "docs/definitions.md", "docs/validation.md")


def active_packages(project: Path) -> list[Path]:
    skills = project / "skills"
    if not skills.is_dir():
        return []
    # Include incomplete packages, while excluding former grouping directories.
    return [p for p in sorted(skills.iterdir())
            if p.is_dir() and not p.name.startswith(".")
            and p.name not in {"core", "local", "legacy", "__pycache__"}]



def validate_package(package: Path, project: Path) -> list[str]:
    errors: list[str] = []
    label = package.relative_to(project).as_posix()
    for relative in REQUIRED_FILES:
        if not (package / relative).is_file():
            errors.append(f"{label}: missing {relative}")

    skill = package / "SKILL.md"
    if skill.is_file():
        source = skill.read_text()
        front_matter = re.match(r"^---\n(.*?)\n---\n", source, re.S)
        if not front_matter:
            errors.append(f"{label}: missing YAML front matter")
            front_matter_source = ""
        else:
            front_matter_source = front_matter.group(1)
        if not re.search(rf"^name: {re.escape(package.name)}$", source, re.M):
            errors.append(f"{label}: front matter name does not match directory")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", package.name):
            errors.append(f"{label}: package name must use lowercase hyphen-case")
        if not re.search(r"^description: .+", source, re.M):
            errors.append(f"{label}: missing front matter description")
        front_matter_fields = re.findall(r"^([A-Za-z][A-Za-z0-9_-]*):", front_matter_source, re.M)
        if set(front_matter_fields) != {"name", "description"}:
            errors.append(
                f"{label}: front matter must contain only name and description"
            )
        if not re.search(r"^# .+", source, re.M):
            errors.append(f"{label}: missing H1 instruction title")

    definitions = package / "docs" / "definitions.md"
    if definitions.is_file():
        source = definitions.read_text()
        has_lifecycle_format = (
            ("## Intention and Purpose" in source or "## Intention" in source)
            and "## Requirements" in source
        )
        has_compact_format = all(
            heading in source
            for heading in ("## Purpose", "## Operation", "## Requirements")
        )
        if not has_lifecycle_format and not has_compact_format:
            errors.append(f"{label}: definitions missing intention and purpose")
        if has_compact_format:
            categories = re.findall(
                r"^- \*\*(Format|Guidelines|Structure|Operation):", source, re.M
            )
            if categories[:3] != ["Format", "Guidelines", "Structure"] or not categories[3:]:
                errors.append(
                    f"{label}: requirements must order Format, Guidelines, Structure, then Operations"
                )
            elif any(category != "Operation" for category in categories[3:]):
                errors.append(
                    f"{label}: requirements after Structure must be Operations"
                )

    validation = package / "docs" / "validation.md"
    if validation.is_file():
        source = validation.read_text()
        has_section_format = all(
            heading in source
            for heading in ("## Structural Validation", "## Requirements Assessment")
        )
        has_bullet_format = bool(
            re.search(r"^- .+ \[(PASSED|FAILED|PENDING)\] -- .+", source, re.M)
        )
        if not has_section_format and not has_bullet_format:
            errors.append(f"{label}: validation missing assessment findings")
        if has_bullet_format:
            invalid_entries = [
                line
                for line in source.splitlines()
                if line.startswith("- ")
                and not re.fullmatch(r"- .+ \[(PASSED|FAILED|PENDING)\] -- .+", line)
            ]
            if invalid_entries:
                errors.append(f"{label}: validation entries must use the standard status format")

    code_path = package / "code"
    python_files = (
        [path for path in code_path.rglob("*.py") if "tests" not in path.parts]
        if code_path.is_dir()
        else []
    )
    if python_files:
        definitions_source = definitions.read_text() if definitions.is_file() else ""
        if "Python is justified" not in definitions_source:
            errors.append(
                f"{label}: Python code requires a documented justification"
            )
        if validation.is_file() and not re.search(
            r"^- Code validation \[(PASSED|FAILED|PENDING)\] -- .+",
            validation.read_text(),
            re.M,
        ):
            errors.append(f"{label}: Python code requires Code validation evidence")
        test_files = list(code_path.rglob("test_*.py"))
        if not test_files:
            errors.append(f"{label}: Python code requires at least one unit-test file")
        for python_file in python_files:
            try:
                compile(python_file.read_text(), str(python_file), "exec")
            except SyntaxError as error:
                errors.append(f"{label}: Python does not compile: {error}")
    return errors


def validate(project: Path) -> list[str]:
    errors: list[str] = []
    packages = active_packages(project)
    if not packages:
        return ["No active skill packages found"]
    for package in packages:
        errors.extend(validate_package(package, project))
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=Path, default=Path("."))
    arguments = parser.parse_args()
    problems = validate(arguments.project.resolve())
    if problems:
        raise SystemExit("\n".join(problems))
    print("Active skill packages follow the standard.")
