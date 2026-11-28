---
name: andrej-karpathy-guidelines
description: Applies Andrej Karpathy's coding behavior guidelines.
---

# Andrej Karpathy Coding Guidelines

Apply the source guidelines before and during coding work. Use them alongside
project-specific instructions. Project requirements, safety constraints, and
the user's explicit instructions take precedence when they conflict with a
general guideline.

Read `CLAUDE.md` for the complete upstream guidelines. They cover thinking
before coding, simplicity, surgical changes, and goal-driven execution.

The complete upstream repository snapshot is preserved under `upstream/`:
- `upstream/skills/karpathy-guidelines/SKILL.md`: canonical portable skill.
- `upstream/.cursor/rules/karpathy-guidelines.mdc` and `upstream/CURSOR.md`:
  Cursor project rule and setup instructions.
- `upstream/.claude-plugin/`: Claude Code plugin and marketplace manifests.
- `upstream/EXAMPLES.md`: worked examples for all four principles.
- `upstream/README.md` and `upstream/README.zh.md`: original bilingual
  documentation.
- `upstream/CLAUDE.md`: upstream source copy. The root `CLAUDE.md` is also
  retained for direct use.

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

## Apply the guidelines

1. Before editing, state assumptions and identify material ambiguity. Ask only
   when the missing information blocks a safe or correct implementation.
2. Prefer the smallest implementation that satisfies the request. Avoid
   speculative features, abstractions, and configurability.
3. Limit edits to files and behavior required by the request. Preserve existing
   style and avoid unrelated cleanup.
4. Define concrete acceptance criteria for multi-step work. Verify each one,
   and continue correcting failures until the criteria pass or a genuine
   external blocker remains.

## Upstream source

- Repository: https://github.com/multica-ai/andrej-karpathy-skills
- File: `CLAUDE.md`
- Branch: `main`
- Source file is retained verbatim in this skill folder.
