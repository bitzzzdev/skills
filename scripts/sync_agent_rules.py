#!/usr/bin/env python3
"""Copy the canonical shared rules into every client instruction template."""

import argparse
from pathlib import Path

from install_agent_instructions import BEGIN, END, FILES, template_parts

RULES_BEGIN = "<!-- BEGIN COMMON AGENT RULES -->"
RULES_END = "<!-- END COMMON AGENT RULES -->"
ROOT = Path(__file__).resolve().parents[1]


def synchronize(source: Path, root_claude: Path, check: bool) -> list[Path]:
    canonical = (source / "AGENTS.md").read_text(encoding="utf-8")
    _, section, _ = template_parts(canonical, "AGENTS.md")
    rules = section.removeprefix(BEGIN).removesuffix(END).strip()
    block = f"{RULES_BEGIN}\n{rules}\n{RULES_END}"
    targets = [source / name for name in FILES if name != "AGENTS.md"]
    targets.append(root_claude)
    stale = []
    for path in targets:
        original = path.read_text(encoding="utf-8")
        prefix, content, suffix = template_parts(original, str(path))
        if RULES_BEGIN in content:
            start = content.index(RULES_BEGIN)
            end = content.index(RULES_END, start) + len(RULES_END)
            content = content[:start] + block + content[end:]
        else:
            content = content.removesuffix(END).rstrip() + f"\n\n{block}\n{END}"
        updated = prefix + content + suffix
        if original != updated:
            stale.append(path)
            if not check:
                path.write_text(updated, encoding="utf-8")
    return stale


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = synchronize(ROOT / "agent-instructions", ROOT / "CLAUDE.md", args.check)
    if args.check and stale:
        for path in stale:
            print(f"Shared rules out of date: {path.relative_to(ROOT)}")
        raise SystemExit(1)
