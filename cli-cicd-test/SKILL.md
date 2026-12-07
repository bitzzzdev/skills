---
name: cli-cicd-test
description: >
  Mandatory CI test workflow for software, applications, libraries, and CLI
  projects that are built or changed. Adds GitHub Actions tests on dev,
  verifies launch behavior, public functions, commands, flags, and
  combinations remotely. Never runs builds or tests locally.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. Fetch the
shared skills repository's latest `dev` branch and refresh this skill before
proceeding. Preserve local changes.

# CLI and Software CI Testing

All builds, installs, tests, type checks, lint checks, and runtime verification
must run in GitHub Actions on the development branch. Never execute these
commands locally, even if the toolchain is installed. Local work is limited to
static source inspection, test authoring, workflow editing, documentation
research, and diff review.

## 1. Inspect the project

- Find entry points, executables, exported APIs, public functions, commands,
  subcommands, flags, and modes from source and manifests.
- Read manifests, lockfiles, runtime pins, README usage, existing tests, and
  GitHub Actions workflows.
- Identify the existing test framework and preserve it unless a documented
  reason justifies a change.
- Map every public behavior to an existing or missing test.
- Do not run `--help`, launch the app, install dependencies, or execute
  project commands locally. Add those checks to GitHub Actions.

## 2. Configure GitHub Actions on dev

Ensure a GitHub Actions workflow triggers on pushes to `dev` or the
designated development branch. In a clean runner, it must install dependencies
from committed manifests and lockfiles, build or install the project, verify
entry points and help output, exercise server health checks where relevant,
and run all tests, type checks, and lint checks. Add missing workflows or jobs
before relying on CI.

## 3. Test every public behavior in CI

Cover valid input and expected output, invalid input and clear non-zero
failures, empty and long input, special characters, missing files, boundaries,
short and long flag forms, compatible and mutually exclusive flags, and
resource lifecycle behavior where relevant.

## 4. Test combinations in CI

Cover chained commands, piped output, flag combinations, order-dependent
operations, create/read/delete workflows, and repeated calls that may reveal
state leaks or resource exhaustion.

## 5. Push and watch

Push source, tests, and workflow changes to dev. Record the exact SHA and use
`ci-watch/SKILL.md` to monitor the matching GitHub Actions run. Inspect every
required job. On failure, read `error-docs-lookup/SKILL.md` and official
online documentation before repairing the root cause. Push the repair and
watch its new SHA. A local result or a successful push is not verification.
GitLab mirror pipelines do not replace GitHub Actions evidence.

## Output

Report public behavior inventory, tests added, GitHub Actions workflow and
run URL, exact commit SHA, required job outcomes, and untested behavior with
reasons.

## Safety

Never expose credentials in test input, workflow files, or logs. Do not weaken
tests, disable jobs, delete broken functionality, or bypass failing checks.
Never run builds or tests locally.

## Skill loop

Before reporting completion, run `skill-router` and re-check the USE/SKIP
decision. Read any newly relevant skill's complete instructions.
