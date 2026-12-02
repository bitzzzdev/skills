---
name: andrej-karpathy-guidelines
description: Applies Andrej Karpathy's coding principles with a behavior-preservation and research-first fix rule. Use when implementing, reviewing, or refactoring code. Minimal changes must fully fix the root cause and preserve the requested feature, integrations, and regression coverage.
---

## Check for skill folder updates

Before applying this skill, check whether the skill folder has updates:

1. Identify the directory where this skill is installed, such as the active repository or the agent's user-level skills directory.
2. If the folder is inside a Git repository, run `git status --short --branch` from that directory, or run `git -C <skill-folder> status --short --branch` from elsewhere:
   ```bash
   git -C <skill-folder> status --short --branch
   ```
3. When network access is available, check for upstream changes:
   ```bash
   git -C <skill-folder> fetch --dry-run
   ```
4. If updates are available, pull them before proceeding. If the folder is not inside a Git repository, use the installed files and report that no upstream check was available.

# Andrej Karpathy Coding Guidelines

The upstream source is preserved verbatim under upstream/. The root CLAUDE.md is the local adaptation for this repository. Read it before implementation.

The principles are:
- Think before coding. Surface material assumptions and verify the architecture.
- Prefer simple implementations over speculative abstractions.
- Keep changes scoped to the task.
- Define observable success criteria and verify them.

## Critical interpretation: minimum implementation, not minimum behavior

"Do the least" means the least complex change that completely fixes the problem while preserving all required behavior. It does not mean removing the failing feature, bypassing the broken path, or deleting code until the error disappears.

For a bug fix:
1. Reproduce the defect or capture the exact failure.
2. Inspect the complete execution path, callers, registration points, configuration, manifests, tests, and related history.
3. Use issue-research to search the project's and upstream issue trackers, maintainer discussions, fixes, and release notes. Use error-docs-lookup for current version-specific documentation.
4. Identify and state the root cause before editing.
5. Repair the cause at the correct layer. Preserve the intended feature and all required integration points.
6. Add a regression test that fails before the fix and passes after it.
7. Verify that the feature remains registered, reachable, and active, then run the original failing check and relevant regression suite.
8. Use systematic-issue-sweep when the same design or error pattern may occur elsewhere.

Never remove a Java file from a mixin configuration, delete the file, disable a module, remove a route, drop a dependency, skip a failing test, or suppress an exception merely to get a green build. Such a change is valid only when the user requested removal or evidence proves that the behavior is obsolete and all static, dynamic, configuration, and registration references have been checked.

## Simplicity and scope

- Avoid speculative features, unnecessary abstractions, and unrelated refactors.
- Reuse the target project's established architecture and helpers.
- Keep existing validation, error handling, security, accessibility, and compatibility behavior.
- Remove only dead code created by the change, or code proven obsolete through a complete reference check.
- If the correct fix requires a larger refactor, do the required work and explain the reason. Do not force an incorrect one-line workaround.
- A shorter diff is not automatically a better diff. Correctness and preserved behavior come first.

## Required review

Before reporting completion, compare the final diff with the acceptance criteria. Confirm that the intended feature still works, all affected call sites and registrations remain correct, regression tests cover the defect, and no unrelated behavior was removed.

The upstream files remain available at:
- upstream/CLAUDE.md
- upstream/skills/karpathy-guidelines/SKILL.md
- upstream/EXAMPLES.md

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
