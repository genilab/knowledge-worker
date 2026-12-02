import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from inherit_writing import install, ENTRY, FILES, PACKAGE, ROOT
from validate_writing import findings, main, GUIDE, prose_files


class WritingTests(unittest.TestCase):
    def test_prose_boundaries(self):
        body = '\n'.join(['> Moreover', '"Furthermore"', '“Moreover', 'continued”',
                          '`Moreover`', '~~~~', 'Moreover', '~~~', 'Furthermore', '~~~~',
                          'Moreover, the result holds.'])
        self.assertEqual(list(findings(body)), [(11, 'signpost', 'Moreover')])

    def test_source_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_dirs = [root / 'assets/knowledge/paper/source', root / 'knowledge/earlier-topic/source']
            for source in source_dirs:
                source.mkdir(parents=True)
                for name in ['manuscript.md', 'input_source.md', 'input_info.md']:
                    (source / name).touch()
            self.assertCountEqual(prose_files(root), [source / 'input_info.md' for source in source_dirs])

    def test_install_rerun_and_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            agents = root / 'AGENTS.md'
            agents.write_text('# Child\n')
            catalog = root / 'skills/skill-maintain/code/validate_skill_catalog.py'
            catalog.parent.mkdir(parents=True)
            catalog.write_text('raise SystemExit(0)\n')
            supplement = root / 'house-style.md'
            supplement.write_text('Project terminology.\n')
            for rel in ["SKILL.md", "docs/definitions.md", "docs/validation.md"]:
                dest = root / PACKAGE / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((ROOT / PACKAGE / rel).read_bytes())
            install(root)
            install(root)
            self.assertEqual(agents.read_text().count(ENTRY), 1)
            self.assertTrue(all((root / path).is_file() for path in FILES))
            self.assertEqual(supplement.read_text(), 'Project terminology.\n')
            self.assertEqual(main(root), 0)
            agents.write_text('# Child\n')
            self.assertEqual(main(root), 1)
            install(root)
            (root / GUIDE).write_text('local edit\n')
            with self.assertRaises(ValueError):
                install(root)
            self.assertEqual((root / GUIDE).read_text(), 'local edit\n')
            self.assertEqual(main(root), 1)
