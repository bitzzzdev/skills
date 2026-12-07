---
name: cli-cicd-test
description: >
  Guides an agent to test a CLI or software project on CI/CD: ensure the
  software launches, run every exported or public function, and exercise
  function combinations. Use it when a CLI, command-line tool, or software
  project is being built or changed and its functions need end-to-end
  verification on CI/CD. Near misses: general test planning
  (testing-strategy), watching CI/CD after a push (ci-watch), or reviewing a
  diff (code-review).
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# CLI/CI-CD Test

Test a CLI or software project on CI/CD so that the software launches and every
function works, alone and in combination. This skill applies when a CLI,
command-line tool, or software project is being built or changed and its
functions need end-to-end verification on CI/CD.

Testing all functions on CI/CD matters because a CLI that builds cleanly can
still fail at runtime: a missing entry point, a wrong flag parser, a broken
subcommand, or two functions that conflict when used together. CI/CD catches
these before a user hits them.

## 0. CI/CD First - Never Test Locally

Never run builds, tests, or type checks locally as a substitute for CI/CD.
All testing must happen on CI/CD for `dev` branches. Pushing to `dev`
triggers CI/CD automatically. Do not run `pytest`, `npm test`, `cargo test`,
`go test ./...`, `make test`, or any test command locally. Push to `dev` and
watch the CI/CD run instead.

## 1. Inspect the project

Before writing or running any test, read the project:

- Find the entry point: the CLI script, `main()` function, `click`/`typer`/
  `argparse` group, or executable script named in `package.json`,
  `pyproject.toml`, `Cargo.toml`, `go.mod`, or a manifest.
- List every public function, subcommand, command, flag, and mode the project
  exposes. Read help text, `--help` output, README usage sections, and the
  source that registers commands.
- Find the existing test framework and CI jobs: pytest, jest, vitest, cargo
  test, go test, make test, or a GitHub Actions/GitLab CI workflow. Match what
  the project already uses; do not add a second framework without a reason.
- Read any existing tests to see which functions and combinations are already
  covered and which are missing.

## 2. Ensure the software launches

Verify the project actually starts before testing individual functions:

- Build or install the project in a clean environment: `pip install -e .`,
  `npm install`, `cargo build`, `go build`, or the project's documented setup.
- Run the entry point with no arguments: the CLI should print help or a usage
  message and exit cleanly (usually exit code 0 or 2 for usage errors, not a
  crash).
- Run the CLI with `--help` and confirm it lists the expected subcommands and
  flags.
- If the project has a server or long-running mode, start it and confirm it
  binds its port and responds to a health check or a simple request.

Record the exact commands used and their exit codes.

## 3. Test every function

For each public function, subcommand, command, flag, or mode:

- Run it in isolation with valid input and confirm it produces the expected
  output and exit code 0.
- Run it with invalid or missing input and confirm it fails gracefully with a
  clear error and a non-zero exit code.
- Run it with edge cases: empty input, very long input, special characters,
  missing files, and boundary values.
- Confirm flags combine correctly: `--flag-a --flag-b`, short and long forms,
  and mutually exclusive flags that should reject each other.
- Write or update a test for each function so CI/CD runs it automatically.

## 4. Test function combinations

Functions that work alone can break together. Test combinations:

- Chain subcommands: output of one command piped or redirected into another.
- Combine flags that should work together and flags that should conflict.
- Call functions in different orders where order matters.
- Test stateful combinations: a function that creates a resource, then a
  function that reads or deletes it.
- Test the same function repeated many times to catch state leaks or resource
  exhaustion.

Document which combinations pass and which fail, with the exact command and
output for each.

## 5. Add tests to CI/CD

Ensure every function and combination runs on every push:

- Add the new tests to the project's existing test suite and CI job.
- Confirm the CI job runs on push and on pull request.
- Record the CI command, e.g. `pytest`, `npm test`, `cargo test`, `go test
  ./...`, or `make test`, and its result.
- Monitor the CI run using provider CLI tools:
  - **GitHub Actions:** `gh run view <run-id>` to inspect jobs, `gh run view <run-id> --log` for live logs, `gh run watch <run-id>` to poll until terminal.
  - **GitLab CI:** `glab pipeline view <pipeline-id>` to inspect jobs and logs.
  - **GitLab (alternate):** `glab ci list --commit <sha>` to list pipelines for a commit.
  - **Vercel:** `vercel ls` to list deployments, `vercel inspect <deployment-url>` for build logs.
  - **Netlify:** `ntl status` or `ntl open:deploy` to view deploy status and logs.
  - **Heroku:** `heroku builds --app <app>` to list builds,
    `heroku builds:info <build-id>` for build details.
  - **Cloudflare Pages:** `wrangler pages deployment list` to list deployments,
    `wrangler pages deployment view <id>` for details.

Use whichever CLI tool matches the CI platform and is installed. If more than one
is available, use the one that gives the clearest evidence for the exact commit SHA.

## Output template

When asked to test a CLI/software project on CI/CD, report:

1. Entry point and how the software launches (command, exit code, help output).
2. Every public function, subcommand, command, flag, and mode found.
3. Which functions and combinations are already tested and which are missing.
4. Results of launch verification: build command, run command, exit codes.
5. Results of per-function tests: valid input, invalid input, edge cases.
6. Results of combination tests: chained commands, flag combinations, repeated
   calls.
7. The CI command added or confirmed, and its pass/fail result.
8. CI provider and run/pipeline URL or ID being watched.
9. CI job status (queued/running/failed/success).
10. Any function or combination that could not be tested, with the reason.

## Examples

Test a new CLI before release:

- "I built a Python CLI with click. Test every subcommand on CI/CD and make
  sure it launches."
- "This Go CLI has five functions. Run them all and their combinations on
  GitHub Actions, and confirm the binary starts."

Test after a change:

- "I added a `--config` flag to the CLI. Test it alone, with other flags, and
  confirm the software still launches on CI/CD."

Monitor CI/CD with CLI tools:

- "Watch the GitHub Actions run with `gh run watch <run-id>` until the test job
  passes."
- "Check the GitLab pipeline status with `glab pipeline view <pipeline-id>`."
- "Poll the GitLab CI pipeline with `glab ci list --commit <sha>`."
- "Check the Vercel deployment with `vercel inspect <deployment-url>`."
- "View Netlify deploy status with `ntl status` or `ntl open:deploy`."
- "Check Heroku build status with `heroku builds --app <app>`."

## Safety

Never put secrets, tokens, passwords, or private data in test input, CI
configuration, or commit messages. Apply `credential-safety` before committing
or pushing. Do not disable, skip, or weaken a failing test to get a green build.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill
set is still correct. Read any newly relevant skill's `SKILL.md` and
re-check the USE/SKIP decision. This keeps the skill loop closed so no
relevant skill is forgotten.
