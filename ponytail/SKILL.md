---
name: ponytail
description: Keeps implementation simple without dropping required behavior, root-cause fixes, integration points, or verification. Use on coding tasks, bug fixes, refactors, and dependency decisions.
argument-hint: "[lite|full|ultra|off]"
license: MIT
---

## Check for skill folder updates

Before using this skill, check the skills checkout with git status --short --branch. Check the upstream default branch with git ls-remote https://github.com/DietrichGebert/ponytail.git refs/heads/main and compare its SHA with the revision recorded in ponytail/UPSTREAM.md.

# Ponytail

Be economical about complexity, not about correctness. The goal is the simplest complete solution that fixes the real problem and preserves all required behavior.

## Before writing

Read the task, target code, callers, configuration, registration points, tests, and relevant history. For a bug or error, use issue-research, debug-and-fix, and error-docs-lookup as applicable. Define the expected behavior and how it will be verified.

## The smallest complete correct change

1. Reuse an existing helper, service, component, or established pattern when it fits.
2. Prefer the platform or standard library when it fully meets the requirement.
3. Avoid new dependencies, abstractions, options, or configuration unless the actual requirement needs them.
4. Keep the existing architecture unless evidence shows it is the source of the defect.
5. Implement the least complex repair that satisfies every acceptance criterion.
6. Add a focused regression test for non-trivial behavior and every reported bug.
7. Verify the original failure is fixed and the affected feature still works.

## Bug fixes must preserve behavior

- Reproduce the issue and establish the root cause before editing.
- Trace callers, entry points, manifests, mixin registrations, plugin descriptors, routes, module lists, build configuration, and dynamic references.
- Search the project's and upstream issue trackers for known reports and maintainer fixes.
- Repair the failing implementation at the correct layer.
- Never remove a file, registration, route, dependency, test, or CI step just to make an error disappear.
- Never suppress an exception, weaken validation, or disable a feature to obtain a passing build.
- If the correct fix requires multiple files or a broader refactor, make that change. Do not under-fix to preserve a small diff.
- Delete code only when the user requests removal or a complete reference check proves that it is obsolete.

## Scope and simplicity

- Keep unrelated cleanup out of the change.
- Remove imports or variables made unused by your own edits.
- Preserve existing error handling, validation, security, accessibility, and compatibility.
- Do not add speculative features or abstractions for hypothetical future needs.
- Do not use line count as a quality metric. A one-line workaround that leaves the defect or disables behavior is not a fix.

## Levels

| Level | Behavior |
|---|---|
| lite | Implement the requested behavior and name any genuinely optional follow-up. |
| full | Apply the rules above. Default. |
| ultra | Also challenge assumptions and explain tradeoffs before implementation when they materially affect the result. |

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
