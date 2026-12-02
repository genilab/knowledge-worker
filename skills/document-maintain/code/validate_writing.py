"""Run the project catalog and writing checks from any checkout."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
GUIDE = Path("skills/document-maintain/docs/writing-style.md")
REVISION = "Project writing standard v1"
DIGEST = "9d18ae78d45d29218b5bdde7ead3281ab250236541a78d6154266758c0f1e85f"
SKIP = {".git", ".venv", "node_modules", "legacy", "__pycache__"}
RULES = {
    "signpost": re.compile(r"\b(?:it should be noted that|in conclusion|moreover|furthermore)\b", re.I),
    "inflated-frame": re.compile(r"\b(?:stands as a testament to|plays a key role in)\b", re.I),
}


def prose_files(root):
    for directory, dirs, names in os.walk(root):
        dirs[:] = sorted(name for name in dirs if name not in SKIP and not name.startswith("."))
        for name in sorted(names):
            path = Path(directory, name)
            rel = path.relative_to(root)
            if path.is_symlink() or path.suffix.lower() not in {".md", ".markdown"} or rel == GUIDE:
                continue
            parts = rel.parts[1:] if rel.parts[:2] == ("assets", "knowledge") else rel.parts
            if parts[0] == "knowledge" and "source" in parts and (
                "original" in parts or not name.endswith("_info.md")
            ):
                continue
            yield path


def findings(body):
    fence = ""
    frontmatter = False
    quoted = ""
    for n, line in enumerate(body.splitlines(), 1):
        if n == 1 and line == "---":
            frontmatter = True
            continue
        if frontmatter:
            frontmatter = line.strip() != "---"
            continue
        if line.lstrip().startswith(">"):
            continue
        mark = re.match(r"^ {0,3}((?:~{3,}|`{3,}))(.*)$", line)
        if mark and not fence:
            fence = mark[1]
            continue
        if fence:
            if mark and mark[1].startswith(fence) and not mark[2].strip():
                fence = ""
            continue
        if line.startswith(("    ", "\t")):
            continue
        line = re.sub(r"(`+).*?\1|\]\([^)]+\)", " ", line)
        # Retain text outside double quotes, including after multiline quotations.
        chars = []
        for ch in line:
            if quoted:
                if ch == quoted:
                    quoted = ""
            elif ch in {'"', '“'}:
                quoted = '”' if ch == '“' else '"'
            else:
                chars.append(ch)
        for rule, pattern in RULES.items():
            for match in pattern.finditer("".join(chars)):
                yield n, rule, match.group()


def main(root):
    guide = root / GUIDE
    errors = []
    if not guide.is_file() or hashlib.sha256(guide.read_bytes()).hexdigest() != DIGEST:
        errors.append(f"{GUIDE}:1: guide-integrity: missing or modified {REVISION}")
    agents = root / "AGENTS.md"
    if not agents.is_file() or not re.search(
        r"\[[^\]\n]+\]\(" + re.escape(GUIDE.as_posix()) + r"\)", agents.read_text(encoding="utf-8")
    ):
        errors.append("AGENTS.md:1: guide-link: missing project-relative writing guide link")
    catalog = root / "skills/skill-maintain/code/validate_skill_catalog.py"
    catalog_status = subprocess.run([sys.executable, "-B", str(catalog), "--project", str(root)]).returncode
    files = warnings = 0
    for file in prose_files(root):
        files += 1
        for line, rule, phrase in findings(file.read_text(encoding="utf-8")):
            print(f"{file.relative_to(root)}:{line}: warning {rule}: {phrase}")
            warnings += 1
    for error in errors:
        print(error)
    print(f"{REVISION} | {files} Markdown files checked | {warnings} warnings | "
          f"{len(errors)} baseline errors | catalog exit {catalog_status}")
    return int(bool(errors or catalog_status))


if __name__ == "__main__":
    sys.exit(main(ROOT))
