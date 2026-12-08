---
name: testing-strategy
description: Designs test strategies and test plans. Use for "how should we test", "test strategy for", "write tests for", "test plan", "what tests do we need", or help with testing approaches, coverage, regression tests, or test architecture.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Testing Strategy

Design effective testing that balances coverage, speed, and maintenance. Base the plan on the code and tooling the project already uses.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `testing-strategy`.

## Testing pyramid

```
        /  E2E  \          Few, slow, high confidence
       / Integration \      Some, medium speed
      /   Unit tests   \    Many, fast, focused
```

## Strategy by component

- API endpoints: unit tests for business logic, integration tests for the HTTP layer, contract tests for consumers.
- Data pipelines: input validation, transformation correctness, idempotency.
- Frontend: component tests, interaction tests, visual regression, accessibility.
- Infrastructure: smoke tests, chaos tests, load tests.
- Installers and scripts: run them in an isolated directory with a dry run and a real run.

## What to cover

Business-critical paths, error handling, edge cases, security boundaries, and data integrity.

Skip trivial getters and setters, framework code, and one-off scripts.

## Process

1. Find the existing test framework, commands, and CI jobs. Match them. Do not add a second framework without a reason.
2. List the behavior that must be preserved. Include registrations, configuration, and integration points, not only functions.
3. Pick the test type for each area, and set coverage targets that the project can sustain.
4. Write example cases: the normal path, the edge cases, and the failure path.
5. Identify gaps in the current coverage.

## Rules

- Every defect fix gets a regression test that fails before the fix and passes after it. Use `debug-and-fix` for the fix.
- Add the tests you write to GitHub Actions on dev. Report the real workflow, SHA, command, and result. Never execute tests locally or claim a pass without a successful CI run.
- Never delete, skip, or weaken a failing test to get a green build. A failing test means the code or the test has a defect: find which.
- Keep tests deterministic. Control time, randomness, network, and ordering, and treat a flaky test as debt for `tech-debt`.
- Use `code-review` to check that the change and its tests match the stated requirements.

## Output

A test plan with what to test, the test type for each area, coverage targets, example cases, and the gaps found in current coverage.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.


## GitHub Actions only verification

This policy overrides any earlier instruction in this skill that suggests
running a build, install, test, type check, lint check, or runtime check
locally. Never execute those checks on the local machine. Configure or update
GitHub Actions on the development branch, push the change, and verify the
exact commit SHA through the GitHub Actions run. Read CI logs and source files
to diagnose failures. Use `error-docs-lookup` to open and read current
official online documentation before fixing syntax, build, dependency, or API
errors. Push root-cause repairs to dev and re-watch each new SHA. GitLab mirror
pipelines and local command output are not verification evidence.


## Software-wide functional coverage

Use cli-cicd-test for every new or modified software project, not only CLI
applications. Build a feature-to-test map for applications, websites,
services, APIs, libraries, packages, desktop software, and mobile software.
Every public command, exported symbol, API route, major feature, and
important state transition needs an automated test or a documented reason
why it cannot be automated.

Provide a non-interactive CLI test runner or headless harness that exercises
real functionality. For CLI products, cover every flag, subcommand, alias,
invalid argument, exit code, output contract, and meaningful option
combination. Add a safe read-only self-test or doctor command when it fits
the product. For GUI and mobile products, use headless browser, emulator,
simulator, API, or integration tooling instead of adding meaningless CLI
flags.

Push completed changes to the development branch without routine
confirmation. Watch CI for the exact SHA. On every failure, read
error-docs-lookup, search the web for the specific error, and open current
official versioned documentation before editing. Push root-cause repairs and
repeat the CI loop. Never claim bug-free behavior; report tested coverage and
remaining gaps.
