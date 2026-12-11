---
name: ci-cd-build-only
description: Efficient CI/CD build validation and artifact generation. Compiles the project, validates dependencies, produces release artifacts, and verifies them without running comprehensive test suites.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# CI/CD build only

This skill validates that a project compiles and produces usable build
artifacts. It focuses on compilation, dependency resolution, and artifact
generation and verification. It does not run unit, integration, end-to-end,
fuzz, stress, or performance testing unless explicitly requested. Basic
artifact smoke testing is permitted to confirm the output is usable.

Use this skill when the requested work is build validation, artifact
generation, or a fast CI gate. Do not use it when comprehensive automated
testing is required; use ci-cd-maximum-testing instead.

## Activation conditions

- The task asks to build, compile, package, or validate a project's build.
- CI/CD needs a build job or artifact workflow added or improved.
- A quick, resource-conscious build check is preferred over full testing.

This skill does not activate for test-authoring, test-expansion, or
full-suite validation requests.

## Execution requirements

1. Inspect the project to detect its language, build system, dependencies, and
   supported platforms.
2. Inspect existing CI/CD workflows before modifying them; preserve working
   steps and registrations.
3. Create or improve CI/CD workflows that install dependencies, perform a clean
   build in a fresh environment, and generate optimized release binaries or
   appropriate build artifacts.
4. Validate dependency installation and resolution.
5. Verify artifact existence, integrity, version, and basic executability.
6. Upload generated artifacts with meaningful names.
7. Apply dependency caching to reduce repeated work.
8. Monitor the actual workflow results and debug build failures until builds
   pass or a genuine external blocker is identified.
9. Never automatically publish a production release or promote a production
   branch.

## Error handling

- If a build fails, retrieve the complete CI log, identify the first causal
  error, and read error-docs-lookup before editing. Open the relevant official
  versioned documentation before applying a fix.
- Use issue-research and debug-and-fix for defects. Fix the root cause, push
  the repair, and rerun the workflow.
- Retry only when logs prove a transient infrastructure failure and retrying
  is safe. Never weaken checks or disable jobs to obtain a green result.

## Security considerations

- Never expose credentials, tokens, or SSH private keys in workflow files or
  logs.
- Use repository secrets for any authenticated step; do not inline secrets.
- Run required builds and tests through the project CI. Use the cloud and CI rules in the active instructions to
  verify access to the configured provider and target.

## Completion and reporting

Report the detected language and build system, the workflow files created or
changed, the artifact names and locations, the build result, and whether all
required build jobs passed or a blocker remains.
