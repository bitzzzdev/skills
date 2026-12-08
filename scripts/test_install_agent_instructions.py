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

    def test_rejects_malformed_markers(self):
        with self.assertRaises(ValueError):
            merge_content(f"{BEGIN}\nno end\n", f"{BEGIN}\nnew\n{END}\n", "AGENTS.md")

if __name__ == "__main__":
    unittest.main()
