#!/usr/bin/env python3
"""Install shared agent instructions without erasing project-specific rules."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path

BEGIN = "<!-- BEGIN SHARED SKILLS INSTRUCTIONS -->"
END = "<!-- END SHARED SKILLS INSTRUCTIONS -->"
FILES = ("AGENTS.md", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md", ".cursor/rules/shared-skills.mdc", ".kiro/steering/shared-skills.md")

def extract_section(content: str, relative: str) -> str:
    if content.count(BEGIN) != 1 or content.count(END) != 1:
        raise ValueError(f"{relative}: template must contain exactly one marker pair")
    start = content.index(BEGIN)
    finish = content.index(END) + len(END)
    if finish <= start:
        raise ValueError(f"{relative}: end marker appears before begin marker")
    return content[start:finish]

def merge_content(existing: str | None, incoming: str, relative: str) -> tuple[str, str]:
    section = extract_section(incoming, relative)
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
        return (existing[:start] + section + existing[finish:]).rstrip() + "\n", "updated"
    separator = "" if not existing or existing.endswith("\n\n") else "\n" if existing.endswith("\n") else "\n\n"
    return existing + separator + section + "\n", "appended"

def install(source: Path, target: Path, dry_run: bool = False) -> list[tuple[str, str]]:
    if target.is_symlink():
        raise ValueError(f"refusing to install into symlinked workspace: {target}")
    plan = []
    for relative in FILES:
        src = source / relative
        if not src.is_file():
            raise FileNotFoundError(f"missing instruction template: {src}")
        dst = target / relative
        if dst.is_symlink():
            raise ValueError(f"refusing to modify symlink: {dst}")
        existing = dst.read_text(encoding="utf-8") if dst.exists() else None
        merged, action = merge_content(existing, src.read_text(encoding="utf-8"), relative)
        plan.append((dst, merged, action))
    results = []
    for dst, merged, action in plan:
        results.append((str(dst), "would-" + action if dry_run else action))
        if not dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(merged, encoding="utf-8")
    return results

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        results = install(args.source.resolve(), args.target.expanduser().absolute(), args.dry_run)
    except (OSError, ValueError) as error:
        print(f"agent instruction installation failed: {error}", file=sys.stderr)
        return 1
    for path, action in results:
        print(f"{action}: {path}")
    print(f"instruction files: {len(results)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
