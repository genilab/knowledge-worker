"""Unit tests for the skill-package validator."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).parents[1] / "validate_skill_catalog.py"
SPEC = importlib.util.spec_from_file_location("skill_validator", MODULE_PATH)
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class SkillValidatorTests(unittest.TestCase):
    def create_package(self, root: Path, name: str = "example") -> Path:
        package = root / "skills" / name
        (package / "docs").mkdir(parents=True)
        (package / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: Example skill.\n---\n\n# Example\n"
        )
        (package / "docs" / "definitions.md").write_text(
            "# Example Definitions\n\n## Intention and Purpose\nExample.\n\n## Requirements\nExample.\n"
        )
        (package / "docs" / "validation.md").write_text(
            "# Example Validation\n\n## Structural Validation\nPENDING\n\n## Requirements Assessment\nPENDING\n"
        )
        catalog = root / "skills" / "INDEX.md"
        catalog.write_text(
            "| Skill | Trigger | Short description | Requirement alignment |\n"
            "| --- | --- | --- | --- |\n"
            f"| [{name}]({name}/SKILL.md) | Example | Example | "
            f"PASS [Evidence]({name}/docs/validation.md) |\n"
        )
        return package

    def test_valid_package_passes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.create_package(root)
            self.assertEqual(VALIDATOR.validate(root), [])

    def test_compact_definition_and_validation_records_pass(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = self.create_package(root)
            (package / "docs" / "definitions.md").write_text(
                "# Example Definitions\n\n## Purpose\nExample.\n\n"
                "## Operation\nExample.\n\n## Requirements\n"
                "- **Format:** Example.\n- **Guidelines:** Example.\n"
                "- **Structure:** Example.\n- **Operation:** Example.\n"
            )
            (package / "docs" / "validation.md").write_text(
                "# Example Validation\n\n- Package [PASSED] -- Example evidence.\n"
            )
            self.assertEqual(VALIDATOR.validate(root), [])

    def test_mismatched_name_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = self.create_package(root)
            (package / "SKILL.md").write_text(
                "---\nname: wrong\ndescription: Example skill.\n---\n\n# Example\n"
            )
            errors = VALIDATOR.validate(root)
            self.assertTrue(any("front matter name" in error for error in errors))

    def test_extra_front_matter_field_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = self.create_package(root)
            (package / "SKILL.md").write_text(
                "---\nname: example\ndescription: Example skill.\nextra: no\n---\n\n"
                "# Example\n"
            )
            errors = VALIDATOR.validate(root)
            self.assertTrue(any("only name and description" in error for error in errors))

    def test_body_cannot_supply_wrong_or_empty_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = self.create_package(root)
            (package / "SKILL.md").write_text(
                "---\nname: wrong\ndescription:  \n---\n\n# Example\n"
                "name: example\ndescription: Only in the body.\n"
            )
            errors = VALIDATOR.validate_package(package, root)
            self.assertTrue(any("front matter name" in error for error in errors))
            self.assertTrue(any("front matter description" in error for error in errors))

    def test_description_requires_text(self) -> None:
        for scalar in ["# comment", '""', "'  ' # empty", "null", ">"]:
            with self.subTest(scalar=scalar):
                self.assertFalse(VALIDATOR.has_description(f"description: {scalar}"))
        self.assertTrue(VALIDATOR.has_description('description: "# is part of the title"'))
        self.assertTrue(VALIDATOR.has_description("description: >\n  Describe a task."))

    def test_header_comment_cannot_supply_body_title(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = self.create_package(root)
            (package / "SKILL.md").write_text(
                "---\n# Comment\nname: example\ndescription: Example.\n---\n\nBody.\n"
            )
            errors = VALIDATOR.validate_package(package, root)
            self.assertTrue(any("H1 instruction title" in error for error in errors))

    def test_repeated_metadata_field_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = self.create_package(root)
            skill = package / "SKILL.md"
            skill.write_text(skill.read_text().replace("name: example", "name: wrong\nname: example"))
            errors = VALIDATOR.validate_package(package, root)
            self.assertTrue(any("once each" in error for error in errors))

    def test_catalog_allows_table_spacing_and_relative_links(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.create_package(root)
            catalog = root / "skills" / "INDEX.md"
            compact = catalog.read_text().replace(" | ", "|").replace("(example/", "(./example/")
            catalog.write_text(compact.replace("|Example|", "|Example with a \\| delimiter|", 1))
            self.assertEqual(VALIDATOR.validate(root), [])

    def test_catalog_reconciles_both_directions(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.create_package(root)
            catalog = root / "skills" / "INDEX.md"
            catalog.write_text(catalog.read_text().replace("example", "ghost"))
            errors = VALIDATOR.validate(root)
            self.assertIn("skills/INDEX.md: missing package example", errors)
            self.assertIn("skills/INDEX.md: stale package ghost", errors)

    def test_catalog_detects_duplicate_and_misdirected_links(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.create_package(root)
            catalog = root / "skills" / "INDEX.md"
            row = catalog.read_text().splitlines()[-1]
            catalog.write_text(catalog.read_text() + row.replace("(example/", "(other/") + "\n")
            errors = VALIDATOR.validate(root)
            self.assertIn("skills/INDEX.md: duplicate package example", errors)
            self.assertIn("skills/INDEX.md: wrong entry point for example", errors)
            self.assertIn("skills/INDEX.md: missing package evidence link for example", errors)

    def test_missing_validation_record_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = self.create_package(root)
            (package / "docs" / "validation.md").unlink()
            errors = VALIDATOR.validate(root)
            self.assertTrue(any("missing docs/validation.md" in error for error in errors))

    def test_python_requires_documented_decision_validation_and_test(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = self.create_package(root)
            (package / "code").mkdir()
            (package / "code" / "worker.py").write_text("def work():\n    return True\n")
            errors = VALIDATOR.validate(root)
            self.assertTrue(any("documented justification" in error for error in errors))
            self.assertTrue(any("Code validation evidence" in error for error in errors))
            self.assertTrue(any("unit-test file" in error for error in errors))

            definitions = package / "docs" / "definitions.md"
            definitions.write_text(
                "# Example Definitions\n\n## Purpose\nExample.\n\n"
                "## Operation\nPython is justified.\n\n## Requirements\n"
                "- **Format:** Example.\n- **Guidelines:** Example.\n"
                "- **Structure:** Example.\n- **Operation:** Example.\n"
            )
            validation = package / "docs" / "validation.md"
            validation.write_text(
                "# Example Validation\n\n"
                "- Code validation [PASSED] -- Example evidence.\n"
            )
            (package / "code" / "tests").mkdir()
            (package / "code" / "tests" / "test_worker.py").write_text(
                "def test_work():\n    assert True\n"
            )
            self.assertEqual(VALIDATOR.validate(root), [])


if __name__ == "__main__":
    unittest.main()
