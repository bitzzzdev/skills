#!/usr/bin/env python3
"""Tests for the shared-skills MCP server installer (dry run only)."""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import install_mcp

REPO = Path(__file__).resolve().parent.parent


class McpInstallerDryRunTests(unittest.TestCase):
    def test_dry_run_copies_server_files_without_installing_deps(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            with patch.object(install_mcp, "data_home", return_value=data):
                install_mcp.install_mcp_server(REPO, dry_run=True)
            mcp_root = data / "devsk" / "mcp"
            self.assertTrue((mcp_root / "mcp-server" / "server.py").is_file())
            self.assertTrue((mcp_root / "agent-instructions" / "AGENTS.md").is_file())
            self.assertTrue((mcp_root / "skill-router" / "SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
