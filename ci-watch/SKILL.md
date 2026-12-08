---
name: ci-watch
description: >
  Mandatory CI/CD verification after every development-branch push and before
  production promotion. Uses GitHub Actions on dev as the authoritative build
  and test environment, watches the exact commit SHA, diagnoses failures from
  CI logs and current official documentation, and follows repair commits until
  required checks pass. Never runs builds or tests locally.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. Fetch the
shared skills repository's latest `dev` branch and refresh this skill before
proceeding. Preserve local changes.

# CI/CD Watch

All builds, installs, tests, type checks, lint checks, and runtime checks must
execute in GitHub Actions on a development branch. Never execute these checks
locally, even when the toolchain is available. Local work is limited to reading
files, inspecting diffs, researching documentation, and editing source or
workflow files.

## Workflow

1. Inspect the repository branch, worktree, recent commits, remote state, and
   existing GitHub Actions workflows.
2. Confirm the workflow triggers on pushes to `dev` or the designated
   development branch. Add missing build and test jobs before relying on CI.
3. Push the change to the development branch and record its full commit SHA.
4. Find the GitHub Actions run for that exact SHA using the GitHub connector or
   documented `gh` commands: `gh run list --branch dev --commit <sha>`,
   `gh run view <run-id>`, and `gh run watch <run-id>`.
5. Inspect every required job and its logs. A green summary is insufficient
   when a required job is skipped, omitted, or missing.
6. Treat only a completed successful run for the exact SHA, with all required
   jobs passed, as verified CI success.
7. If a job fails, retrieve the complete log and identify the first causal
   error. Read `error-docs-lookup/SKILL.md` and open the relevant official
   online documentation, versioned syntax reference, changelog, or migration
   guide before editing. Search snippets alone are not evidence.
8. Use `issue-research` and `debug-and-fix` for defects. Inspect files and CI
   logs, repair the root cause, add regression coverage, push the repair to
   dev, and watch the new SHA. Never reproduce the failed build or tests
   locally.
9. Retry without a code change only when logs prove a transient infrastructure
   failure and retrying is safe. Never weaken checks, delete tests, disable
   jobs, or bypass branch protection.
10. Before promotion, verify the passing SHA equals the development branch
    head and follow `deploy-checklist/SKILL.md`.

GitLab may synchronize repository content, but its pipeline is not validation
evidence. GitHub Actions is authoritative. If GitHub Actions cannot be queried
or no run is created, report the exact blocker and do not claim success.

## Output

Report the development branch, exact SHA, GitHub Actions run URL, required job
results, failures and repair SHA, and whether the commit is verified for
promotion.

## Safety

Never claim CI passed based on a successful push, local test, queued run, a
green badge for another SHA, a partial job set, or a pipeline that never
started. Never run builds or tests locally. Never force-push or rewrite shared
history.

## Skill loop

Before reporting completion, run `skill-router` and re-check the USE/SKIP
decision. Read any newly relevant skill's complete instructions.


## Automatic development push and repair loop

The user's standing instruction pre-authorizes routine commits and pushes
to the configured development branch. Do not ask whether to push completed
work or a repair.

After each push, identify the workflow run for the exact full SHA, wait for
all required jobs, and inspect their logs. On every failure, read
error-docs-lookup, search the web for the exact error, and open official
versioned documentation before editing. Use issue-research and debug-and-fix
where applicable. Repair the root cause, add regression coverage, push the
repair, and watch the new SHA. Repeat until all required checks pass or a
genuine external blocker is proven. Never disable or weaken tests to obtain
a green result.
