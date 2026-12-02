---
name: tech-debt
description: Identifies, categorizes, and prioritizes technical debt. Use for "tech debt", "technical debt audit", "what should we refactor", "code health", code quality questions, refactoring priorities, or a maintenance backlog.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Tech Debt Management

Systematically find, categorize, and prioritize technical debt, then plan remediation that fits beside feature work.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `tech-debt`.

## Categories

| Type | Examples | Risk |
|---|---|---|
| Code debt | Duplicated logic, poor abstractions, magic numbers | Bugs, slow development |
| Architecture debt | A monolith that should be split, the wrong data store | Scaling limits |
| Test debt | Low coverage, flaky tests, missing integration tests | Regressions ship |
| Dependency debt | Outdated libraries, unmaintained dependencies | Security vulnerabilities |
| Documentation debt | Missing runbooks, stale READMEs, tribal knowledge | Onboarding pain |
| Infrastructure debt | Manual deploys, no monitoring, no infrastructure as code | Incidents, slow recovery |

## Prioritization

Score each item:

- Impact: how much it slows the team down, 1 to 5.
- Risk: what happens if it is not fixed, 1 to 5.
- Effort: how hard the fix is, 1 to 5. Lower effort means higher priority.

Priority = (Impact + Risk) x (6 - Effort)

## Process

1. Inspect the repository: TODO and FIXME markers, dependency age, test coverage and flaky tests, CI failures, duplicated code, and files with a long history of bug fixes.
2. Record each item with evidence: a file path, a command output, or a link. No evidence, no item.
3. Score the items and sort them.
4. Group the work into phases that can run alongside feature work.

## Rules

- Debt is not a license to delete. Before proposing to remove code, follow the preserved-behavior checks in `code-review`: check static, dynamic, and configuration references. A removal needs evidence that the code is obsolete.
- Deliberate shortcuts that were recorded on purpose belong in `ponytail-debt`. Use `ponytail-audit` for a repository audit of bugs, security, and verified dead code. Use this skill to rank and plan the whole backlog.
- Do not invent business impact figures. Mark an estimate as an estimate.
- A fix to a defect still goes through `debug-and-fix`. Use `systematic-issue-sweep` when the same pattern repeats.

## Output

A prioritized list with estimated effort, the business justification for each item, and a phased remediation plan. Record the plan with `documentation`.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
