import tempfile
import unittest
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch
from scripts.install import install, NAME
from scripts.validate import validate_frontmatter

class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.source = self.root / "source"
        self.source.mkdir()
        (self.source / "SKILL.md").write_text("test")
        self.project = self.root / "project"
        self.project.mkdir()

    def run_install(self):
        return install(self.source, self.project, ".agents/skills")

    def test_symlink_escape(self):
        try:
            (self.project / ".agents").symlink_to(self.source, target_is_directory=True)
        except OSError:
            self.skipTest("Symlinks unavailable")
        with self.assertRaises(ValueError):
            self.run_install()
        self.assertFalse((self.source / "skills").exists())

    def test_failed_copy(self):
        def fail(source, destination):
            destination.mkdir()
            raise OSError("copy failed")
        with patch("scripts.install.shutil.copytree", side_effect=fail):
            with self.assertRaises(OSError):
                self.run_install()
        self.assertEqual(list((self.project / ".agents/skills").iterdir()), [])

    def test_concurrent(self):
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(lambda _: self.run_install(), range(8)))
        self.assertTrue(all(p == results[0] for p in results))
        self.assertEqual((results[0] / "SKILL.md").read_text(), "test")

    def test_different_existing_install(self):
        destination = self.run_install()
        (destination / "SKILL.md").write_text("modified")
        with self.assertRaises(ValueError):
            self.run_install()
        self.assertEqual((destination / "SKILL.md").read_text(), "modified")

class ValidationTests(unittest.TestCase):
    def test_invalid_descriptions(self):
        for value in ("# comment", "true", "123", "[]", "[", '""'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_frontmatter(f"---\nname: {NAME}\ndescription: {value}\n---\n")

    def test_valid_description(self):
        validate_frontmatter(f"---\nname: {NAME}\ndescription: >\n  A valid description.\n---\n")
