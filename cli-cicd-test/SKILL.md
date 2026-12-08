---
name: cli-cicd-test
description: >
  Mandatory CI and functional test workflow for every new or modified
  software project, including applications, websites, services, APIs,
  libraries, packages, desktop and mobile software, and CLI tools. Ensures
  automated CI exists, builds the deliverable, and exercises public behavior
  through CLI or headless test interfaces.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. Preserve local changes.

# Software CI and Functional Testing

Use this skill for every software project created, changed, or repaired.
This includes command-line tools, libraries, APIs, websites, backend
services, desktop applications, mobile applications, and software packages.
A successful compile or launch is not proof that the product works.

## 1. Inventory the public surface

Inspect source code, manifests, lockfiles, entry points, exports, commands,
subcommands, flags, API routes, screens, major features, persistent state,
integrations, and existing tests.

Create a feature-to-test map. Every public command, exported function,
documented API, user-facing feature, and important state transition must map
to an automated test or a specific reason it cannot be automated. New
functionality must include its tests in the same change.

Read the project's existing CI workflow and preserve its test framework.
Do not introduce a second test framework without a clear reason.

## 2. Ensure CI exists

Every software project must have automated CI. Create or repair a GitHub
Actions workflow when the project uses GitHub and no suitable workflow
exists. For other repositories, use the project's primary CI provider.

The workflow must trigger on development-branch pushes and relevant pull
requests. Use a clean runner and install dependencies from committed
manifests and lockfiles. Run the applicable formatting, lint, type-check,
unit, integration, functional, and end-to-end checks. Build or package the
actual deliverable, then launch it or exercise its public entry point.

Use a platform, architecture, runtime, or language-version matrix when the
project claims compatibility across those environments. Do not claim an
environment is supported merely because it was packaged.

Keep validation separate from production deployment. Normal development
pushes must not publish a production release.

## 3. Provide a non-interactive test interface

Every software project needs a way to test real functionality without
requiring a person to operate the interface manually.

For CLI software:
- Exercise every command, subcommand, option, alias, default, invalid
  argument, exit code, stdout and stderr contract, stdin and pipe behavior,
  file input and output, and meaningful option combination.
- Test `--help` and `--version` when the product exposes them.
- Add a safe, read-only `--self-test`, `doctor`, or equivalent diagnostic
  command when it fits the product. It must return a non-zero exit status
  when a required internal check fails and must not mutate production data.
- Add machine-readable output such as JSON only when it is useful to
  automation and fits the product's interface.
- Do not invent fake flags that bypass or merely imitate real behavior.

For web and GUI applications:
- Provide a CLI test runner, package script, or test harness that exercises
  the real application logic without interactive manual steps.
- Use headless browser automation, API clients, emulators, simulators,
  accessibility tooling, or integration drivers for UI-specific behavior.
- Keep core business logic testable without rendering the full interface.
- Do not add meaningless CLI flags to a GUI-only application.

For libraries and SDKs:
- Exercise every exported public symbol, documented example, error contract,
  serialization boundary, and supported runtime.
- Add integration tests using a representative consumer where practical.

For services and APIs:
- Exercise every route, authentication and authorization boundary, request
  validation rule, response contract, persistence operation, and failure path.
- Use isolated test accounts and fixtures. Never write to production data.

## 4. Verify behavior, not just process startup

Cover the cases that apply to the product:
- Normal, invalid, missing, empty, malformed, oversized, and boundary input.
- Unicode, whitespace, special characters, and path handling.
- Every public flag, route, command, exported function, and feature.
- Compatible, conflicting, repeated, and order-dependent option combinations.
- Persistence, restart recovery, cleanup, and resource lifecycle.
- Authentication and authorization boundaries without real credentials.
- Network failures, timeouts, retries, cancellation, and partial responses.
- Concurrent operations and state isolation.
- Install, upgrade, uninstall, reset, and rollback paths when supported.
- Accessibility and browser interaction for user-facing interfaces.

Use deterministic fixtures, temporary directories, mocked external services,
and isolated test accounts. Tests must not expose credentials or write to
production systems.

## 5. Close the CI feedback loop

1. Add or update CI and functional tests before considering implementation
   complete.
2. Review the feature-to-test map for uncovered public behavior.
3. Push completed work to the configured development branch without asking
   for routine confirmation. Record the full commit SHA.
4. Use `ci-watch/SKILL.md` to monitor the run for that exact SHA and inspect
   every required job.
5. On every build, compile, syntax, type, lint, install, test, runtime, or CI
   failure, read `error-docs-lookup/SKILL.md`, search the web for the exact
   versioned error, and open current official documentation before editing.
6. Use `issue-research` and `debug-and-fix` where applicable. Fix the root
   cause, add regression coverage, push the repair, and watch the new SHA.
7. Repeat until required checks pass or a genuine external blocker prevents
   progress. Never stop to ask whether to push a routine repair.
8. Never delete functionality, remove tests, skip jobs, weaken assertions,
   suppress errors, or bypass checks to obtain a green pipeline.

For this shared skills repository, GitHub Actions on GitHub `dev` is the
authoritative test environment. GitLab is a content mirror only.

## Completion report

Report the CI workflow, development branch, exact commit SHA, matching CI
run URL, required job results, feature-to-test coverage, CLI or headless test
interfaces, supported environments, skipped cases, and known limitations.

Do not claim software is bug-free. State exactly what was exercised and what
remains unverified.

## Skill loop

Before reporting completion, rerun `skill-router` and read any newly
relevant skill's complete instructions.
