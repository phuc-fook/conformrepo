"""An existing target must also be part of the configured scan."""

import tempfile
import unittest
from pathlib import Path

import yaml

from conformrepo import run_audit


class ReferenceScopeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.config = self.root / "config.yaml"
        self.repository = {"include_roots": ["."], "suffixes": [".md"]}

    def audit(self):
        config = {
            "configuration_version": "0.1",
            "repository": self.repository,
            "reference_bindings": [{
                "id": "guide", "select": "guide.md", "extractor": "markdown-link",
                "relative_mode": "by-syntax",
            }],
            "exit_policy": {"fail_on": ["error"]},
        }
        self.config.write_text(yaml.safe_dump(config), encoding="utf-8")
        return run_audit(self.config)

    def check_scope(self, target, **wider_scope):
        path = self.root / target
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("Target", encoding="utf-8")
        (self.root / "guide.md").write_text(f"[Help](./{target})", encoding="utf-8")

        narrow = self.audit()
        self.assertEqual(1, narrow.exit_code)
        self.assertEqual(["REFERENCE_TARGET_MISSING"], [f.code for f in narrow.findings])
        self.assertEqual(target, narrow.findings[0].details["normalized_target"])
        self.assertNotIn(target, narrow.discovered_paths)

        self.repository.update(wider_scope)
        wide = self.audit()
        self.assertEqual(0, wide.exit_code)
        self.assertEqual((), wide.findings)
        self.assertIn(target, wide.discovered_paths)

    def test_excluded_directory(self):
        self.repository["exclude_roots"] = ["help"]
        self.check_scope("help/index.md", exclude_roots=[])

    def test_extensionless_text_target(self):
        self.check_scope("NOTICE", suffixes=[".md", ""])

    def test_source_file_target(self):
        self.check_scope("demo.py", suffixes=[".md", ".py"])
