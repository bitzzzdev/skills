#!/usr/bin/env python3
"""Expose the shared instruction files and skill library over local MCP."""

import argparse
import re
from pathlib import Path

import yaml
from mcp.server import MCPServer

ROOT = Path(__file__).resolve().parents[1]
ROUTING = (
    "Apply the project's native instructions and nested rules. Run skill-router "
    "to select skills for the current request. Open each selected SKILL.md and "
    "its required references with read_skill. Refresh routing when scope changes."
)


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


def make_server(root: Path, personal: bool = False) -> MCPServer:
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

    return server


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--personal", action="store_true", help="Include opt-in personal skills.")
    args = parser.parse_args()
    make_server(ROOT, personal=args.personal).run()
