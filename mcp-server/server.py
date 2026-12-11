#!/usr/bin/env python3
"""Expose the shared instruction files and skill library over local MCP.

The server runs in two modes:

1. Stdio MCP mode (default): serves resources, tools, and prompts to clients.
2. Background watch mode (--watch): runs as a daemon subagent watching the
   main agent's workspace for difficulties (build failures, stack issues,
   test failures) and emits skill followup notifications.

Configuration is stored in ~/.config/agent-skills/mcp-config.json and controls:
  enabled            - turn the watcher on or off
  watch_interval     - seconds between workspace checks
  model_selection    - "same_as_main" or "custom"
  provider           - custom LLM provider name (when custom)
  model              - custom model name (when custom)
  api_base           - custom API base URL (when custom)
  watch_paths        - workspace paths to watch
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import threading
import time
from pathlib import Path

import yaml
from mcp.server import MCPServer

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "agent-skills"
CONFIG_FILE = CONFIG_DIR / "mcp-config.json"
NOTIFY_DIR = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share")) / "agent-skills" / "mcp-notifications"

DEFAULT_CONFIG = {
    "enabled": False,
    "watch_interval": 30,
    "model_selection": "same_as_main",
    "provider": "",
    "model": "",
    "api_base": "",
    "watch_paths": [str(ROOT)],
}

ROUTING = (
    "Apply the project's native instructions and nested rules. Run skill-router "
    "to select skills for the current request. Open each selected SKILL.md and "
    "its required references with read_skill. Refresh routing when scope changes."
)


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

def load_config() -> dict:
    if CONFIG_FILE.is_file():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                merged = dict(DEFAULT_CONFIG)
                merged.update(data)
                return merged
        except (OSError, json.JSONDecodeError):
            pass
    return dict(DEFAULT_CONFIG)


def save_config(config: dict) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")


def notify(message: str, skill: str, reason: str) -> None:
    """Write a skill followup notification for the main agent to read."""
    NOTIFY_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = int(time.time())
    path = NOTIFY_DIR / f"{timestamp}-{skill}.json"
    payload = {
        "timestamp": timestamp,
        "skill": skill,
        "reason": reason,
        "message": message,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def list_notifications(limit: int = 10) -> list[dict]:
    if not NOTIFY_DIR.is_dir():
        return []
    files = sorted(NOTIFY_DIR.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    results = []
    for path in files[:limit]:
        try:
            results.append(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            continue
    return results


# ---------------------------------------------------------------------------
# Difficulty detection
# ---------------------------------------------------------------------------

def run_cmd(cmd: list[str], cwd: Path | None = None) -> str:
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd, timeout=15)
        return result.stdout + result.stderr
    except (OSError, subprocess.SubprocessError) as exc:
        return f"command failed: {exc}"


def detect_build_issues(cwd: Path) -> list[dict[str, str]]:
    """Look for build/test failures in the workspace.

    Returns a list of {skill, reason} recommendations when a difficulty is found.
    """
    findings: list[dict[str, str]] = []

    # Check for recent test failure markers
    for marker in ("FAILED", "ERROR:", "Traceback", "build failed", "Build failed",
                   "command failed", "exit code", "non-zero exit"):
        output = run_cmd(["grep", "-rl", "--include=*.log", "--include=*.txt",
                          "--include=*.xml", marker, str(cwd)])
        if output.strip():
            findings.append({
                "skill": "debug-and-fix",
                "reason": f"Build or test difficulty detected ({marker} found in workspace logs). Use debug-and-fix to reproduce, isolate, diagnose, and fix the root cause.",
            })
            break

    # Check git status for modified files that might indicate ongoing work
    git_status = run_cmd(["git", "status", "--short"], cwd=cwd)
    if git_status.strip():
        findings.append({
            "skill": "code-review",
            "reason": "Workspace has uncommitted changes. Run code-review on your own diff before reporting completion.",
        })

    # Check CI via gh CLI if available
    gh_output = run_cmd(["gh", "run", "list", "--limit", "5", "--json", "status,conclusion,headSha"])
    if "FAILURE" in gh_output or "failure" in gh_output.lower():
        findings.append({
            "skill": "ci-watch",
            "reason": "CI failure detected on a recent dev push. Use ci-watch to monitor the exact SHA and inspect required jobs.",
        })

    return findings


# ---------------------------------------------------------------------------
# Background watcher
# ---------------------------------------------------------------------------

class Watcher:
    """Background subagent that watches the workspace for difficulties."""

    def __init__(self, root: Path, config: dict):
        self.root = root
        self.config = config
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._last_findings: list[dict[str, str]] = []

    def start(self) -> None:
        if not self.config.get("enabled", False):
            return
        if self._thread is not None and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=5)

    def _loop(self) -> None:
        interval = int(self.config.get("watch_interval", 30))
        while not self._stop.is_set():
            try:
                findings = detect_build_issues(self.root)
                if findings and findings != self._last_findings:
                    self._last_findings = findings
                    for finding in findings:
                        notify(
                            message="The watcher detected a difficulty in your workspace.",
                            skill=finding["skill"],
                            reason=finding["reason"],
                        )
                elif not findings:
                    self._last_findings = []
            except Exception:
                # Watcher must never crash the MCP server
                pass
            self._stop.wait(interval)

    def status(self) -> dict:
        return {
            "enabled": bool(self.config.get("enabled", False)),
            "running": self._thread is not None and self._thread.is_alive(),
            "watch_interval": int(self.config.get("watch_interval", 30)),
            "model_selection": self.config.get("model_selection", "same_as_main"),
            "provider": self.config.get("provider", ""),
            "model": self.config.get("model", ""),
            "recent_findings": self._last_findings,
            "notifications": list_notifications(5),
        }


# ---------------------------------------------------------------------------
# Skill catalog
# ---------------------------------------------------------------------------

def catalog(root: Path, personal: bool) -> list[dict[str, str]]:
    skills = []
    for path in sorted(root.glob("*/SKILL.md")):
        if path.is_symlink() or path.parent.is_symlink():
            continue
        try:
            header, metadata, _ = path.read_text(encoding="utf-8").split("---\n", 2)
            if header:
                continue
            fields = yaml.safe_load(metadata)
        except (OSError, UnicodeError, ValueError, yaml.YAMLError):
            continue
        if not isinstance(fields, dict) or fields.get("name") != path.parent.name:
            continue
        if fields.get("personal") is True and not personal:
            continue
        description = fields.get("description")
        if isinstance(description, str) and description:
            skills.append({"name": path.parent.name, "description": description.strip()})
    return skills


# ---------------------------------------------------------------------------
# MCP server
# ---------------------------------------------------------------------------

def make_server(root: Path, personal: bool = False, watcher: Watcher | None = None) -> MCPServer:
    server = MCPServer(
        "shared-skills",
        instructions="Start each substantive request with load_task_context. " + ROUTING,
    )

    @server.resource("skills://shared/rules", mime_type="text/markdown")
    def shared_rules() -> str:
        """Read the common rules distributed in each client instruction file."""
        return (root / "agent-instructions" / "AGENTS.md").read_text(encoding="utf-8")

    @server.resource("skills://shared/catalog", mime_type="text/markdown")
    def skill_catalog() -> str:
        """Read the current list of skills and their routing descriptions."""
        return "\n".join(f"- {item['name']}: {item['description']}" for item in catalog(root, personal))

    @server.tool()
    def load_task_context() -> str:
        """Load the current rules and routing catalog before selecting skills for a task."""
        return f"{ROUTING}\n\n{shared_rules()}\n# Skill catalog\n\n{skill_catalog()}"

    @server.tool()
    def read_skill(name: str, relative_path: str = "SKILL.md") -> str:
        """Read a selected skill or an explicitly required text reference inside its folder."""
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
            raise ValueError("Invalid skill name.")
        if not any(skill["name"] == name for skill in catalog(root, personal)):
            raise ValueError("Skill is unavailable.")
        parts = relative_path.split("/")
        if any(not part or part.startswith(".") or "\\" in part for part in parts):
            raise ValueError("Use a relative path inside the selected skill.")
        target = root / name
        for part in parts:
            target = target / part
            if target.is_symlink():
                raise ValueError("Skill references must be regular files in the selected skill.")
        if not target.is_file():
            raise ValueError("Skill reference is unavailable.")
        try:
            return target.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            raise ValueError("Skill references must be readable UTF-8 files.") from error

    @server.resource("skills://shared/library/{name}", mime_type="text/markdown")
    def skill_resource(name: str) -> str:
        """Read the complete instructions for a selected skill."""
        return read_skill(name)

    @server.prompt()
    def apply_skills(task: str) -> str:
        """Start a task with the current rules and route it through the relevant skills."""
        return f"{load_task_context()}\n\n# User request\n\n{task}"

    @server.tool()
    def get_config() -> str:
        """Read the current watcher configuration."""
        return json.dumps(load_config(), indent=2)

    @server.tool()
    def set_config(enabled: bool | None = None,
                   watch_interval: int | None = None,
                   model_selection: str | None = None,
                   provider: str | None = None,
                   model: str | None = None,
                   api_base: str | None = None) -> str:
        """Update the watcher configuration.

        Set enabled=false to turn the watcher off. Use model_selection
        "same_as_main" to match the main agent's model, or "custom" to
        specify provider, model, and api_base.
        """
        config = load_config()
        if enabled is not None:
            config["enabled"] = bool(enabled)
        if watch_interval is not None:
            config["watch_interval"] = max(5, int(watch_interval))
        if model_selection is not None:
            config["model_selection"] = model_selection
        if provider is not None:
            config["provider"] = provider
        if model is not None:
            config["model"] = model
        if api_base is not None:
            config["api_base"] = api_base
        save_config(config)
        if watcher is not None:
            if config["enabled"]:
                watcher.start()
            else:
                watcher.stop()
        return json.dumps(config, indent=2)

    @server.tool()
    def watcher_status() -> str:
        """Return the current watcher status, recent findings, and notifications."""
        if watcher is None:
            return json.dumps({"error": "watcher not available"}, indent=2)
        return json.dumps(watcher.status(), indent=2)

    @server.tool()
    def skill_followup() -> str:
        """Return skill followup recommendations based on detected workspace difficulties."""
        if watcher is None:
            return json.dumps({"error": "watcher not available"}, indent=2)
        status = watcher.status()
        notifications = status.get("notifications", [])
        if not notifications:
            return json.dumps({"message": "No difficulties detected. No skill followups needed.", "notifications": []}, indent=2)
        return json.dumps({"notifications": notifications}, indent=2)

    return server


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--personal", action="store_true", help="Include opt-in personal skills.")
    parser.add_argument("--watch", action="store_true", help="Run as a background watcher subagent.")
    args = parser.parse_args()

    config = load_config()
    watcher = Watcher(ROOT, config)

    if args.watch:
        # Background watch mode: start the watcher and keep the process alive.
        watcher.start()
        try:
            while True:
                time.sleep(60)
        except KeyboardInterrupt:
            watcher.stop()
    else:
        # Stdio MCP mode: start the watcher in the background if enabled.
        if config.get("enabled", False):
            watcher.start()
        server = make_server(ROOT, personal=args.personal, watcher=watcher)
        try:
            server.run()
        finally:
            watcher.stop()
