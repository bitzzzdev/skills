#!/usr/bin/env python3
"""Register shared UserPromptSubmit context for local Codex and Claude Code."""

import argparse
import json
import os
import shlex
import sys
import tempfile
from pathlib import Path


def plan_hook(path: Path, command: str) -> dict | None:
    if path.is_symlink():
        raise ValueError(f"Refusing to modify symlink: {path}")
    settings = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if not isinstance(settings, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    hooks = settings.setdefault("hooks", {})
    if not isinstance(hooks, dict):
        raise ValueError(f"Expected a hooks object in {path}")
    entries = hooks.setdefault("UserPromptSubmit", [])
    if not isinstance(entries, list):
        raise ValueError(f"Expected a UserPromptSubmit array in {path}")
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("hooks"), list):
            raise ValueError(f"Invalid UserPromptSubmit entry in {path}")
        if any(
            isinstance(hook, dict) and hook.get("command") == command
            for hook in entry["hooks"]
        ):
            return None
    entries.append({"hooks": [{"type": "command", "command": command}]})
    return settings


def save_settings(path: Path, settings: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as stream:
        staged = Path(stream.name)
        try:
            json.dump(settings, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
            stream.flush()
            os.replace(staged, path)
        finally:
            staged.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    codex = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    claude = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser()
    try:
        source = args.source.resolve(strict=True)
        command = f"cat -- {shlex.quote(str(source))}"
        paths = (codex / "hooks.json", claude / "settings.json")
        plans = [(path, plan_hook(path, command)) for path in paths]
        for path, settings in plans:
            if settings is None:
                print(f"Prompt hook already installed in {path}")
            elif args.dry_run:
                print(f"Would install prompt hook in {path}")
            else:
                save_settings(path, settings)
                print(f"Installed prompt hook in {path}")
    except (OSError, ValueError) as error:
        print(f"Prompt hook installation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
