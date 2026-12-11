#!/usr/bin/env python3
"""Install shared agent instructions and maintain registered workspaces."""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

BEGIN = "<!-- BEGIN SHARED SKILLS INSTRUCTIONS -->"
END = "<!-- END SHARED SKILLS INSTRUCTIONS -->"
FILES = (
    "AGENTS.md", "CLOUD.md", "OPENCODE.md", "CODEX.md", "COPILOT.md", "CURSOR.md",
    "CLAUDE.md", "GEMINI.md", "KIRO.md",
    ".github/copilot-instructions.md",
    ".cursor/rules/shared-skills.mdc",
    ".kiro/steering/shared-skills.md",
)


def default_registry() -> Path:
    configured = os.environ.get("XDG_CONFIG_HOME", "").strip()
    candidate = Path(configured).expanduser() if configured else Path.home() / ".config"
    if not candidate.is_absolute():
        candidate = Path.home() / ".config"
    return candidate / "agent-skills" / "workspaces.json"


def template_parts(content: str, relative: str) -> tuple[str, str, str]:
    if content.count(BEGIN) != 1 or content.count(END) != 1:
        raise ValueError(f"{relative}: template must contain exactly one marker pair")
    start = content.index(BEGIN)
    finish = content.index(END) + len(END)
    if finish <= start:
        raise ValueError(f"{relative}: end marker appears before begin marker")
    return content[:start], content[start:finish], content[finish:]


def apply_frontmatter(existing: str, prefix: str, relative: str) -> str:
    if not prefix.startswith("---\n"):
        return existing
    required = prefix.splitlines()[1:-1]
    if existing.startswith("---\n"):
        closing = existing.find("\n---\n", 4)
        if closing < 0:
            raise ValueError(f"{relative}: existing YAML frontmatter is not closed")
        lines, body = existing[4:closing].splitlines(), existing[closing + 5:]
    else:
        lines, body = [], existing
    for item in required:
        if ":" not in item:
            continue
        key = item.split(":", 1)[0].strip()
        matches = [i for i, line in enumerate(lines) if line.split(":", 1)[0].strip() == key]
        if matches:
            if key in {"alwaysApply", "inclusion"}:
                lines[matches[0]] = item
        else:
            lines.append(item)
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def merge_content(existing: str | None, incoming: str, relative: str) -> tuple[str, str]:
    prefix, section, suffix = template_parts(incoming, relative)
    if existing is None:
        return incoming.rstrip() + "\n", "created"
    starts, ends = existing.count(BEGIN), existing.count(END)
    if starts != ends or starts > 1:
        raise ValueError(f"{relative}: existing managed markers are incomplete or duplicated")
    if starts == 1:
        start = existing.index(BEGIN)
        finish = existing.index(END) + len(END)
        if finish <= start:
            raise ValueError(f"{relative}: existing end marker appears before begin marker")
        updated = apply_frontmatter(existing[:start] + section + existing[finish:], prefix, relative)
        return updated.rstrip() + "\n", "updated"
    updated = apply_frontmatter(existing, prefix, relative)
    separator = "" if not updated or updated.endswith("\n\n") else "\n" if updated.endswith("\n") else "\n\n"
    return updated + separator + section + suffix, "appended"


def normalize_workspace(value: str | Path) -> str:
    path = Path(value).expanduser()
    if path.is_symlink():
        raise ValueError(f"refusing to register symlinked workspace: {path}")
    return str(path.resolve())


def install(source: Path, target: Path, dry_run: bool = False) -> list[tuple[str, str]]:
    target = target.expanduser()
    if target.is_symlink():
        raise ValueError(f"refusing to install into symlinked workspace: {target}")
    if target.exists() and not target.is_dir():
        raise ValueError(f"workspace target is not a directory: {target}")
    target = target.resolve()
    plan = []
    for relative in FILES:
        source_file = source / relative
        if not source_file.is_file():
            raise FileNotFoundError(f"missing instruction template: {source_file}")
        destination = target / relative
        for parent in destination.parents:
            if parent.is_symlink():
                raise ValueError(f"refusing to write through symlinked directory: {parent}")
            if parent == target:
                break
        if destination.is_symlink():
            raise ValueError(f"refusing to modify symlink: {destination}")
        existing = destination.read_text(encoding="utf-8") if destination.exists() else None
        merged, action = merge_content(existing, source_file.read_text(encoding="utf-8"), relative)
        plan.append((destination, merged, action))
    results = []
    for destination, merged, action in plan:
        results.append((str(destination), "would-" + action if dry_run else action))
        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(merged, encoding="utf-8")
    return results


def load_registry(registry: Path) -> list[str]:
    if registry.is_symlink():
        raise ValueError(f"refusing to read symlinked workspace registry: {registry}")
    if not registry.exists():
        return []
    try:
        data = json.loads(registry.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"cannot read workspace registry {registry}: {error}") from error
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("workspaces"), list):
        raise ValueError(f"invalid workspace registry format: {registry}")
    paths = data["workspaces"]
    if any(not isinstance(item, str) or not Path(item).is_absolute() for item in paths):
        raise ValueError(f"workspace registry contains an invalid path: {registry}")
    return list(dict.fromkeys(paths))


def save_registry(registry: Path, workspaces: list[str]) -> None:
    if registry.is_symlink():
        raise ValueError(f"refusing to overwrite symlinked workspace registry: {registry}")
    registry.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps({"version": 1, "workspaces": sorted(set(workspaces))}, indent=2) + "\n"
    fd, temporary = tempfile.mkstemp(prefix=".workspaces.", suffix=".tmp", dir=registry.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, 0o600)
        os.replace(temporary, registry)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--registry", type=Path, default=default_registry())
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--target", type=Path, help="install and register a workspace, then refresh all registered workspaces")
    group.add_argument("--refresh-registered", action="store_true")
    group.add_argument("--forget", type=Path, help="unregister a workspace without deleting its files")
    group.add_argument("--list", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    source, registry = args.source.resolve(), args.registry.expanduser().absolute()
    try:
        workspaces = load_registry(registry)
        if args.list:
            for workspace in workspaces:
                print(workspace)
            print(f"registered workspaces: {len(workspaces)}")
            return 0
        if args.forget is not None:
            target = normalize_workspace(args.forget)
            updated = [item for item in workspaces if item != target]
            if len(updated) == len(workspaces):
                print(f"workspace was not registered: {target}")
            elif args.dry_run:
                print(f"would-unregister: {target}")
            else:
                save_registry(registry, updated)
                print(f"unregistered: {target}")
            return 0

        new_target = None
        if args.target is not None:
            target = normalize_workspace(args.target)
            if target not in workspaces:
                new_target = target
                workspaces.append(target)
                print(f"{'would-register' if args.dry_run else 'register-after-install'}: {target}")
            else:
                print(f"already registered: {target}")

        if not workspaces:
            print(f"registered workspaces: 0 ({registry})")
            return 0

        total = 0
        for workspace in workspaces:
            path = Path(workspace)
            is_new = workspace == new_target
            if not path.exists() and is_new and not args.dry_run:
                path.mkdir(parents=True, exist_ok=True)
            if not path.is_dir() and not (args.dry_run and is_new):
                print(f"skipped missing workspace (kept registered): {workspace}", file=sys.stderr)
                continue
            print(f"refreshing workspace: {workspace}")
            total += len(install(source, path, args.dry_run))

        if new_target is not None and not args.dry_run:
            save_registry(registry, workspaces)
            print(f"registered: {new_target}")
        print(f"instruction files processed: {total}")
        print(f"registered workspaces: {len(workspaces)} ({registry})")
    except (OSError, ValueError) as error:
        print(f"agent instruction installation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
