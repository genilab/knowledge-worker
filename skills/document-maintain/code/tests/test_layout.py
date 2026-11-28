import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_layout import CONTROLS, GUIDE, ROOT, validate


class LayoutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        for name in ["AGENTS.md", "INDEX.md", "skills/INDEX.md", GUIDE, *CONTROLS]:
            target = self.project / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        shutil.copytree(ROOT / "skills", self.project / "skills", dirs_exist_ok=True)
        for name in ["README.md", "assets/diagrams"]:
            source = ROOT / name
            if source.is_dir():
                shutil.copytree(source, self.project / name)
            elif source.is_file():
                shutil.copyfile(source, self.project / name)

    def test_project_controls_and_extensions(self):
        self.assertEqual(validate(self.project), [])
        (self.project / "manuals").mkdir()
        (self.project / CONTROLS[1]).rename(self.project / "requirements.md")
        errors = "\n".join(validate(self.project))
        self.assertIn("undocumented project folder", errors)
        self.assertIn("move project control", errors)
        self.assertIn("missing or empty", errors)

    def test_nested_package_and_bad_owner(self):
        package = self.project / "skills/group/nested/SKILL.md"
        package.parent.mkdir(parents=True)
        package.write_text("# Nested\n")
        agents = self.project / "AGENTS.md"
        agents.write_text(agents.read_text().replace("skills/project-maintain/SKILL.md", "missing/SKILL.md"))
        errors = "\n".join(validate(self.project))
        self.assertIn("direct children", errors)
        self.assertIn("unresolved skill owner", errors)

    def test_parent_drift(self):
        (self.project / GUIDE).write_text("Local replacement\n")
        self.assertTrue(any(GUIDE in message for message in validate(self.project, ROOT)))
