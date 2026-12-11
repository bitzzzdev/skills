#!/usr/bin/env python3
"""Install the shared-skills MCP server and per-agent client configurations.

Copies the skills checkout (mcp-server, agent-instructions and every skill)
into a user-local data directory so any agent can run the shared-skills MCP
server from any workspace, then writes MCP client configuration for the
supported agents: Codex, OpenCode, Claude Code, Aider, Kilo Code and Pi CLI.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXCLUDED = {".git", "node_modules", "__pycache__", ".pytest_cache"}
MCP_DIR_NAME = "mcp-server"


def data_home() -> Path:
    configured = os.environ.get("XDG_DATA_HOME", "").strip()
    base = Path(configured).expanduser() if configured else Path.home() / ".local/share"
    if not base.is_absolute():
        base = Path.home() / ".local/share"
    return base


def mcp_root() -> Path:
    return data_home() / "devsk" / "mcp"


def skills_repo() -> Path:
    return data_home() / "devsk" / "skills"


def install_python_requirements(requirements: Path, dry_run: bool = False) -> None:
    """Install Python requirements, prompting to break system packages if needed."""
    base_cmd = [sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
                "-r", str(requirements)]
    if dry_run:
        print(f"Would install Python dependencies: {' '.join(base_cmd[4:])}")
        return
    try:
        subprocess.run(base_cmd, check=True)
        return
    except subprocess.CalledProcessError:
        output = subprocess.run(base_cmd, capture_output=True, text=True).stderr
        if "externally-managed-environment" not in output:
            raise
    # Prompt the user before breaking system packages.
    try:
        answer = input(
            f"Python environment is externally managed. Install dependencies with "
            f"--break-system-packages? [y/N]: "
        )
    except EOFError:
        answer = "n"
    if answer.strip().lower() == "y":
        subprocess.run(base_cmd + ["--break-system-packages"], check=True)
    else:
        print("Skipping Python dependency installation; MCP server may lack required packages.")


def copy_tree(source: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination, ignore=shutil.ignore_patterns(*EXCLUDED))


def install_mcp_server(source: Path, dry_run: bool = False) -> Path:
    root = mcp_root()
    root.mkdir(parents=True, exist_ok=True)
    # Mirror the skills checkout so the MCP server can discover skills and rules.
    copy_tree(source, root)
    if dry_run:
        print(f"Would install MCP server files under {root}")
        print(f"Would install Python dependencies: mcp PyYAML")
        return root
    requirements = source / MCP_DIR_NAME / "requirements.txt"
    if requirements.is_file():
        install_python_requirements(requirements)
    print(f"Installed MCP server at {root / MCP_DIR_NAME / 'server.py'}")
    return root


def codex_config_path() -> Path:
    return Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "config.toml"


def claude_config_path() -> Path:
    return Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "settings.json"


def opencode_config_path() -> Path:
    xdg = os.environ.get("XDG_CONFIG_HOME", "")
    base = Path(xdg).expanduser() if xdg and Path(xdg).is_absolute() else Path.home() / ".config"
    return base / "opencode" / "config.json"


def aider_config_path() -> Path:
    return Path.home() / ".aider.conf.yml"


def kilo_config_path() -> Path:
    return Path.home() / ".config" / "kilo" / "config.json"


def pi_config_path() -> Path:
    return Path.home() / ".config" / "pi" / "config.json"


def server_command(root: Path) -> list[str]:
    return ["python3", str(root / MCP_DIR_NAME / "server.py")]


def write_codex(root: Path, dry_run: bool) -> None:
    path = codex_config_path()
    lines = [
        "",
        "# Shared skills MCP server (installed by devsk).",
        '[mcp_servers.shared-skills]',
        f'command = "python3"',
        f'args = ["{root / MCP_DIR_NAME / "server.py"}"]',
    ]
    block = "\n".join(lines) + "\n"
    if dry_run:
        print(f"Would write Codex MCP config: {path}")
        print(block)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    if "mcp_servers.shared-skills" in existing:
        print(f"Codex MCP config already present in {path}")
    else:
        path.write_text((existing.rstrip() + "\n" if existing else "") + block, encoding="utf-8")
        print(f"Wrote Codex MCP config: {path}")


def write_json_mcp(path: Path, root: Path, label: str, dry_run: bool) -> None:
    if dry_run:
        print(f"Would write {label} MCP config: {path}")
        print(json.dumps({"mcpServers": {"shared-skills": {"command": "python3",
              "args": [str(root / MCP_DIR_NAME / "server.py")]}}}, indent=2))
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    settings = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if not isinstance(settings, dict):
        settings = {}
    settings.setdefault("mcpServers", {})["shared-skills"] = {
        "command": "python3",
        "args": [str(root / MCP_DIR_NAME / "server.py")],
    }
    path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {label} MCP config: {path}")


def write_aider(root: Path, dry_run: bool) -> None:
    path = aider_config_path()
    block = (
        "# Shared skills MCP server (installed by devsk).\n"
        "mcp_servers:\n"
        "  shared-skills:\n"
        f"    command: python3\n"
        f"    args:\n"
        f"      - {root / MCP_DIR_NAME / 'server.py'}\n"
    )
    if dry_run:
        print(f"Would write Aider MCP config: {path}")
        print(block)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    path.write_text((existing.rstrip() + "\n\n" if existing else "") + block, encoding="utf-8")
    print(f"Wrote Aider MCP config: {path}")


def write_manual(root: Path, path: Path, label: str, dry_run: bool) -> None:
    snippet = json.dumps({"mcpServers": {"shared-skills": {"command": "python3",
        "args": [str(root / MCP_DIR_NAME / "server.py")]}}}, indent=2)
    if dry_run:
        print(f"Would print {label} MCP config snippet (manual step): {path}")
        print(snippet)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(snippet + "\n", encoding="utf-8")
    print(f"Wrote {label} MCP config snippet: {path}")
    print("Add the shared-skills entry above to your agent's MCP client configuration manually.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True,
                        help="skills repository checkout root")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    source = args.source.expanduser().resolve(strict=True)
    root = install_mcp_server(source, args.dry_run)
    write_codex(root, args.dry_run)
    write_json_mcp(claude_config_path(), root, "Claude Code", args.dry_run)
    write_json_mcp(opencode_config_path(), root, "OpenCode", args.dry_run)
    write_aider(root, args.dry_run)
    write_manual(root, kilo_config_path(), "Kilo Code", args.dry_run)
    write_manual(root, pi_config_path(), "Pi CLI", args.dry_run)
    print(f"\nMCP server root: {root}")
    print("Server entry: python3 " + str(root / MCP_DIR_NAME / "server.py"))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"MCP server installation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
