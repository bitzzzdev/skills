from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from install_agent_instructions import BEGIN, END, FILES, default_registry, install, load_registry, merge_content


class AgentInstructionInstallerTests(unittest.TestCase):
    def make_templates(self, source: Path) -> None:
        for relative in FILES:
            path = source / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            prefix = ""
            if relative.endswith(".mdc"):
                prefix = "---\ndescription: Shared instructions\nalwaysApply: true\n---\n"
            elif relative.endswith(".kiro/steering/shared-skills.md"):
                prefix = "---\ninclusion: always\n---\n"
            path.write_text(prefix + f"{BEGIN}\nmanaged {relative}\n{END}\n", encoding="utf-8")

    def run_cli(self, source: Path, registry: Path, *args: str) -> subprocess.CompletedProcess[str]:
        script = Path(__file__).with_name("install_agent_instructions.py")
        return subprocess.run(
            [sys.executable, str(script), "--source", str(source), "--registry", str(registry), *args],
            check=False, capture_output=True, text=True,
        )

    def test_creates_root_and_native_agent_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target = root / "templates", root / "workspace"
            self.make_templates(source)
            self.assertEqual(len(install(source, target)), len(FILES))
            for relative in FILES:
                self.assertIn("managed " + relative, (target / relative).read_text(encoding="utf-8"))

    def test_refresh_preserves_custom_content(self):
        old = f"custom heading\n{BEGIN}\nold\n{END}\ncustom footer\n"
        new = f"{BEGIN}\nnew\n{END}\n"
        merged, action = merge_content(old, new, "AGENTS.md")
        self.assertEqual(action, "updated")
        self.assertIn("custom heading", merged)
        self.assertIn("custom footer", merged)
        self.assertIn("new", merged)
        self.assertNotIn("old", merged)

    def test_appends_when_file_has_no_managed_section(self):
        merged, action = merge_content("existing rules\n", f"{BEGIN}\nshared\n{END}\n", "AGENTS.md")
        self.assertEqual(action, "appended")
        self.assertTrue(merged.startswith("existing rules\n"))
        self.assertIn("shared", merged)

    def test_frontmatter_is_preserved_and_required_values_are_enforced(self):
        incoming = "---\ninclusion: always\n---\n" + f"{BEGIN}\nnew\n{END}\n"
        existing = "---\ninclusion: manual\ncustomKey: value\n---\nproject rule\n" + f"{BEGIN}\nold\n{END}\n"
        merged, action = merge_content(existing, incoming, ".kiro/steering/shared-skills.md")
        self.assertEqual(action, "updated")
        self.assertTrue(merged.startswith("---\n"))
        self.assertIn("inclusion: always", merged)
        self.assertIn("customKey: value", merged)
        self.assertIn("project rule", merged)
        self.assertNotIn("old", merged)

    def test_real_templates_keep_native_metadata_and_supplements(self):
        source = Path(__file__).resolve().parents[1] / "agent-instructions"
        for relative in FILES:
            incoming = (source / relative).read_text(encoding="utf-8")
            merged, action = merge_content("existing project rules\n", incoming, relative)
            self.assertEqual(action, "appended")
            self.assertIn("existing project rules", merged)
        self.assertIn("OpenCode", (source / "OPENCODE.md").read_text(encoding="utf-8"))
        self.assertIn("Codex", (source / "CODEX.md").read_text(encoding="utf-8"))
        self.assertIn("Copilot", (source / "COPILOT.md").read_text(encoding="utf-8"))
        self.assertIn("alwaysApply: true", (source / ".cursor/rules/shared-skills.mdc").read_text(encoding="utf-8"))
        self.assertIn("inclusion: always", (source / ".kiro/steering/shared-skills.md").read_text(encoding="utf-8"))

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target = root / "templates", root / "workspace"
            self.make_templates(source)
            self.assertEqual(len(install(source, target, True)), len(FILES))
            self.assertFalse(target.exists())

    def test_cli_registers_workspace_and_default_refresh_updates_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target, registry = root / "templates", root / "workspace", root / "config/workspaces.json"
            self.make_templates(source)
            first = self.run_cli(source, registry, "--target", str(target))
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertIn(str(target.resolve()), load_registry(registry))
            agents = target / "AGENTS.md"
            agents.write_text(agents.read_text(encoding="utf-8").replace("managed AGENTS.md", "outdated"), encoding="utf-8")
            refresh = self.run_cli(source, registry, "--refresh-registered")
            self.assertEqual(refresh.returncode, 0, refresh.stderr)
            self.assertIn("managed AGENTS.md", agents.read_text(encoding="utf-8"))
            self.assertNotIn("outdated", agents.read_text(encoding="utf-8"))

    def test_cli_deduplicates_lists_and_unregisters_workspaces(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target, registry = root / "templates", root / "workspace", root / "config/workspaces.json"
            self.make_templates(source)
            for _ in range(2):
                result = self.run_cli(source, registry, "--target", str(target))
                self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(load_registry(registry)), 1)
            listing = self.run_cli(source, registry, "--list")
            self.assertEqual(listing.returncode, 0, listing.stderr)
            self.assertIn(str(target.resolve()), listing.stdout)
            forget = self.run_cli(source, registry, "--forget", str(target))
            self.assertEqual(forget.returncode, 0, forget.stderr)
            self.assertEqual(load_registry(registry), [])

    def test_cli_dry_run_does_not_register_or_create_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target, registry = root / "templates", root / "workspace", root / "config/workspaces.json"
            self.make_templates(source)
            result = self.run_cli(source, registry, "--target", str(target), "--dry-run")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(target.exists())
            self.assertFalse(registry.exists())
            self.assertIn("would-register:", result.stdout)

    def test_registry_respects_xdg_config_home_and_falls_back_when_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            custom = home / "custom-config"
            with patch("install_agent_instructions.Path.home", return_value=home):
                with patch.dict(os.environ, {"XDG_CONFIG_HOME": str(custom)}):
                    self.assertEqual(default_registry(), custom / "agent-skills/workspaces.json")
                with patch.dict(os.environ, {"XDG_CONFIG_HOME": ""}):
                    self.assertEqual(default_registry(), home / ".config/agent-skills/workspaces.json")
                with patch.dict(os.environ, {"XDG_CONFIG_HOME": "relative-config"}):
                    self.assertEqual(default_registry(), home / ".config/agent-skills/workspaces.json")

    def test_registry_rejects_invalid_data_and_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            registry = root / "workspaces.json"
            registry.write_text(json.dumps({"version": 2, "workspaces": []}), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_registry(registry)
            actual = root / "actual.json"
            actual.write_text('{"version":1,"workspaces":[]}', encoding="utf-8")
            link = root / "link.json"
            link.symlink_to(actual)
            with self.assertRaises(ValueError):
                load_registry(link)

    def test_refuses_symlinked_parent_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target = root / "templates", root / "workspace"
            self.make_templates(source)
            target.mkdir()
            outside = root / "outside"
            outside.mkdir()
            (target / ".github").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                install(source, target)
            self.assertFalse((outside / "copilot-instructions.md").exists())

    def test_refuses_malformed_markers_and_symlink_destinations(self):
        with self.assertRaises(ValueError):
            merge_content(f"{BEGIN}\nno end\n", f"{BEGIN}\nnew\n{END}\n", "AGENTS.md")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target = root / "templates", root / "workspace"
            self.make_templates(source)
            target.mkdir()
            actual = root / "actual.md"
            actual.write_text("do not change\n", encoding="utf-8")
            (target / "AGENTS.md").symlink_to(actual)
            with self.assertRaises(ValueError):
                install(source, target)
            self.assertEqual(actual.read_text(encoding="utf-8"), "do not change\n")


if __name__ == "__main__":
    unittest.main()
