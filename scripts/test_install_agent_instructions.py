from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from install_agent_instructions import BEGIN, END, FILES, install, merge_content


class AgentInstructionInstallerTests(unittest.TestCase):
    def test_creates_all_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target = root / "templates", root / "workspace"
            for relative in FILES:
                path = source / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"{BEGIN}\nmanaged {relative}\n{END}\n", encoding="utf-8")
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

    def test_appends_agent_imports_to_existing_files(self):
        incoming = f"{BEGIN}\n@AGENTS.md\nshared instructions\n{END}\n"
        merged, action = merge_content("project rules\n", incoming, "CLAUDE.md")
        self.assertEqual(action, "appended")
        self.assertIn("@AGENTS.md", merged)
        self.assertIn("project rules", merged)

    def test_adds_always_on_frontmatter_to_existing_cursor_and_kiro_files(self):
        cursor = "---\ndescription: Shared instructions\nalwaysApply: true\n---\n"
        kiro = "---\ninclusion: always\n---\n"
        for relative, prefix in ((".cursor/rules/shared-skills.mdc", cursor), (".kiro/steering/shared-skills.md", kiro)):
            incoming = prefix + f"{BEGIN}\nshared instructions\n{END}\n"
            merged, action = merge_content("project rules\n", incoming, relative)
            self.assertEqual(action, "appended")
            self.assertTrue(merged.startswith("---\n"))
            self.assertIn("project rules", merged)
            self.assertIn("shared instructions", merged)

    def test_refresh_preserves_custom_content_and_managed_frontmatter(self):
        incoming = "---\ninclusion: always\n---\n" + f"{BEGIN}\nnew managed\n{END}\n"
        existing = "---\ninclusion: manual\ncustomKey: value\n---\nproject rule\n" + f"{BEGIN}\nold managed\n{END}\n"
        merged, action = merge_content(existing, incoming, ".kiro/steering/shared-skills.md")
        self.assertEqual(action, "updated")
        self.assertTrue(merged.startswith("---\n"))
        self.assertIn("inclusion: always", merged)
        self.assertIn("customKey: value", merged)
        self.assertIn("project rule", merged)
        self.assertNotIn("old managed", merged)

    def test_real_templates_keep_imports_and_frontmatter_when_appending(self):
        source = Path(__file__).resolve().parents[1] / "agent-instructions"
        for relative in FILES:
            incoming = (source / relative).read_text(encoding="utf-8")
            merged, action = merge_content("existing project rules\n", incoming, relative)
            self.assertEqual(action, "appended")
            self.assertIn("existing project rules", merged)
            if relative in {"CLAUDE.md", ".github/copilot-instructions.md"}:
                self.assertIn("@AGENTS.md", merged)
            if relative == ".cursor/rules/shared-skills.mdc":
                self.assertTrue(merged.startswith("---\n"))
                self.assertIn("alwaysApply: true", merged)
            if relative == ".kiro/steering/shared-skills.md":
                self.assertTrue(merged.startswith("---\n"))
                self.assertIn("inclusion: always", merged)

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target = root / "templates", root / "workspace"
            for relative in FILES:
                path = source / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"{BEGIN}\nmanaged\n{END}\n", encoding="utf-8")
            self.assertEqual(len(install(source, target, True)), len(FILES))
            self.assertFalse(target.exists())

    def test_refuses_malformed_markers(self):
        with self.assertRaises(ValueError):
            merge_content(f"{BEGIN}\nno end\n", f"{BEGIN}\nnew\n{END}\n", "AGENTS.md")

    def test_refuses_symlink_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target = root / "templates", root / "workspace"
            for relative in FILES:
                path = source / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"{BEGIN}\nmanaged\n{END}\n", encoding="utf-8")
            target.mkdir()
            actual = root / "actual.md"
            actual.write_text("do not change\n", encoding="utf-8")
            (target / "AGENTS.md").symlink_to(actual)
            with self.assertRaises(ValueError):
                install(source, target)
            self.assertEqual(actual.read_text(encoding="utf-8"), "do not change\n")


if __name__ == "__main__":
    unittest.main()
