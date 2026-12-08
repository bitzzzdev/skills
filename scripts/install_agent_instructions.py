#!/usr/bin/env python3
"""Install shared agent instructions without erasing project-specific rules."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

BEGIN = "<!-- BEGIN SHARED SKILLS INSTRUCTIONS -->"
END = "<!-- END SHARED SKILLS INSTRUCTIONS -->"
FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".github/copilot-instructions.md",
    ".cursor/rules/shared-skills.mdc",
    ".kiro/steering/shared-skills.md",
)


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

    template_lines = prefix.splitlines()[1:-1]
    if existing.startswith("---\n"):
        closing = existing.find("\n---\n", 4)
        if closing < 0:
            raise ValueError(f"{relative}: existing YAML frontmatter is not closed")
        header_lines = existing[4:closing].splitlines()
        body = existing[closing + 5:]
    else:
        header_lines = []
        body = existing

    for required_line in template_lines:
        if ":" not in required_line:
            continue
        key = required_line.split(":", 1)[0].strip()
        matches = [i for i, line in enumerate(header_lines) if line.split(":", 1)[0].strip() == key]
        if matches:
            if key in {"alwaysApply", "inclusion"}:
                header_lines[matches[0]] = required_line
        else:
            header_lines.append(required_line)

    header = "---\n" + "\n".join(header_lines) + "\n---\n"
    return header + body.lstrip("\n")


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
        updated = existing[:start] + section + existing[finish:]
        updated = apply_frontmatter(updated, prefix, relative)
        return updated.rstrip() + "\n", "updated"

    updated = apply_frontmatter(existing, prefix, relative)
    separator = "" if not updated or updated.endswith("\n\n") else "\n" if updated.endswith("\n") else "\n\n"
    return updated + separator + prefix[len(prefix):] + section + suffix, "appended"


def install(source: Path, target: Path, dry_run: bool = False) -> list[tuple[str, str]]:
    if target.is_symlink():
        raise ValueError(f"refusing to install into symlinked workspace: {target}")

    plan = []
    for relative in FILES:
        source_file = source / relative
        if not source_file.is_file():
            raise FileNotFoundError(f"missing instruction template: {source_file}")
        destination = target / relative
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
