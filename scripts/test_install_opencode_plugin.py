"""Tests for the OpenCode plugin installer."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from install_opencode_plugin import (
    MANAGED_MARKER,
    PLUGIN_NAME,
    REPOSITORY_MARKER,
    install_plugin,
)


class InstallOpenCodePluginTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.source = self.root / "skills" / "opencode-plugin"
        (self.source / "src").mkdir(parents=True)
        (self.source / "package.json").write_text('{"name":"test-plugin"}\n')
        (self.source / "src" / "index.ts").write_text("export default {}\n")
        (self.source / "src" / "core.ts").write_text("export {}\n")
        self.config = self.root / "config" / "opencode"

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def test_installs_plugin_and_repository_location(self) -> None:
        target = install_plugin(self.source, self.config)
        self.assertEqual(target, self.config / "plugins" / PLUGIN_NAME)
        self.assertEqual((target / "src" / "index.ts").read_text(), "export default {}\n")
        self.assertTrue((target / MANAGED_MARKER).is_file())
        self.assertEqual(
            (target / REPOSITORY_MARKER).read_text().strip(),
            str(self.source.parent.resolve()),
        )

    def test_repeat_install_refreshes_managed_plugin(self) -> None:
        target = install_plugin(self.source, self.config)
        (target / "src" / "index.ts").write_text("stale local copy\n")
        (self.source / "src" / "index.ts").write_text("new plugin version\n")
        install_plugin(self.source, self.config)
        self.assertEqual((target / "src" / "index.ts").read_text(), "new plugin version\n")

    def test_refuses_unmanaged_existing_plugin(self) -> None:
        target = self.config / "plugins" / PLUGIN_NAME
        target.mkdir(parents=True)
        (target / "user-file").write_text("keep")
        with self.assertRaisesRegex(ValueError, "unmanaged"):
            install_plugin(self.source, self.config)
        self.assertEqual((target / "user-file").read_text(), "keep")

    def test_refuses_symlink_plugin_destination(self) -> None:
        target = self.config / "plugins" / PLUGIN_NAME
        target.parent.mkdir(parents=True)
        real = self.root / "real-plugin"
        real.mkdir()
        target.symlink_to(real, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlink"):
            install_plugin(self.source, self.config)

    def test_dry_run_does_not_write_files(self) -> None:
        target = install_plugin(self.source, self.config, dry_run=True)
        self.assertFalse(target.exists())
        self.assertFalse(target.parent.exists())

    def test_rejects_incomplete_source(self) -> None:
        incomplete = self.root / "incomplete"
        incomplete.mkdir()
        with self.assertRaisesRegex(ValueError, "incomplete"):
            install_plugin(incomplete, self.config)


if __name__ == "__main__":
    unittest.main()
