"""Install the portable writing and layout files into an initialized TeamK-family checkout."""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[3]
PACKAGE = Path("skills/document-maintain")
FILES = [
    PACKAGE / "docs/writing-style.md",
    PACKAGE / "docs/project-layout.md",
    PACKAGE / "code/validate_layout.py",
    PACKAGE / "code/tests/test_layout.py",
    PACKAGE / "code/validate_writing.py",
    PACKAGE / "code/inherit_writing.py",
    PACKAGE / "code/tests/test_writing.py",
    Path(".github/workflows/teamk-writing.yml"),
]
ENTRY = "Apply the [TeamK writing guide](skills/document-maintain/docs/writing-style.md) to project-authored documentation, instructions and generated prose. Preserve supplied text and quotations. Record domain conventions in a separate project supplement. Run `python3 -B skills/document-maintain/code/validate_writing.py` during project validation and full verification."

LAYOUT_ENTRY = "Follow the [TeamK project layout](skills/document-maintain/docs/project-layout.md) in this project and its descendants. Run `python3 -B skills/document-maintain/code/validate_layout.py` during project validation and verification."


def install(target):
    target = target.resolve()
    agents = target / "AGENTS.md"
    original = agents.read_text(encoding="utf-8")
    if not (target / "skills/skill-maintain/code/validate_skill_catalog.py").is_file():
        raise ValueError("Initialize the reusable skill baseline first")
    for filename, marker in [
        ("docs/definitions.md", "Python is justified"),
        ("docs/validation.md", "- Code validation [PASSED]"),
        ("SKILL.md", "[TeamK writing guide](docs/writing-style.md)"),
    ]:
        control = target / PACKAGE / filename
        if not control.is_file() or marker not in control.read_text(encoding="utf-8"):
            raise ValueError(f"Merge the current document-maintain baseline before installation: {control.name}")
    for rel in FILES:
        source, dest = ROOT / rel, target / rel
        if not source.is_file():
            raise ValueError(f"Missing baseline file: {rel}")
        if dest.resolve() != dest or (dest.exists() and
                (not dest.is_file() or dest.read_bytes() != source.read_bytes())):
            raise ValueError(f"Review target customization before updating {rel}")
    if agents.resolve() != agents:
        raise ValueError("Use a project-owned AGENTS.md")
    for rel in FILES:
        dest = target / rel
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / rel, dest)
    additions = [entry for entry in (ENTRY, LAYOUT_ENTRY) if entry not in original]
    if additions:
        with agents.open("a", encoding="utf-8") as out:
            out.write("\n" + "\n\n".join(additions) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    try:
        install(parser.parse_args().target)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
