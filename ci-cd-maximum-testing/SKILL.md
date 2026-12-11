---
name: ci-cd-maximum-testing
description: Comprehensive automated CI/CD testing, debugging, optimization, and integration validation across formatting, linting, static analysis, tests, builds, artifacts, performance, and cross-platform compatibility.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# CI/CD maximum testing

This skill performs the maximum meaningful automated validation appropriate to
the project, not merely compilation or superficial testing. It adapts the
testing strategy to the project's architecture and does not blindly introduce
irrelevant testing tools.

It generates release artifacts through CI/CD, records their commit SHA,
version, and checksum, retrieves and tests the exact generated artifacts, and
validates real runtime behavior instead of relying exclusively on mocks.

Use this skill when comprehensive automated validation is required. Use
ci-cd-build-only when only a build and artifact check is needed.

## Activation conditions

- The task asks for maximum, comprehensive, or full automated testing.
- A project needs a complete CI/CD validation matrix.
- Artifact validation, performance measurement, or cross-platform testing is
  required.

This skill does not replace ci-cd-build-only for build-only requests.

## Testing scope

Automatically identify and implement applicable checks:

- Formatting, linting, static analysis, and type checking.
- Dependency validation and vulnerability scanning.
- Secret scanning and security analysis.
- Debug and optimized release builds.
- Unit, integration, end-to-end, regression, and snapshot tests.
- Property-based testing and fuzz testing.
- Stress, concurrency, and reliability testing.
- Memory leak detection and resource cleanup.
- Invalid input, edge cases, and failure recovery.
- API, CLI, configuration, plugin, and component testing.
- Platform and architecture compatibility.
- Installation and uninstallation testing.
- Performance benchmarking and regression detection.
- Cross-repository and dependency integration testing.
- Actual CI-generated binary and artifact validation.

Adapt the list to the project. Omit checks that do not apply.

## Actual artifact testing

1. Generate release artifacts through CI/CD.
2. Record each artifact's commit SHA, version, and checksum.
3. Retrieve and test the exact generated artifacts.
4. Validate real runtime behavior instead of relying exclusively on mocks.
5. Test dependent repositories against the actual generated artifacts where
   applicable.
6. Record exact tested repository versions for reproducibility.

## Continuous debugging

1. Monitor actual workflow results.
2. Inspect failed workflow logs.
3. Identify root causes.
4. Implement fixes.
5. Add regression tests.
6. Commit and push corrections.
7. Rerun CI/CD.
8. Verify failures are resolved.

Repeat until all mandatory checks pass or a genuine external blocker prevents
progress. Never disable failing tests, suppress legitimate errors, fabricate
results, or claim untested functionality works.

## Optimization

Measure and optimize applicable build times, startup times, CPU and memory
consumption, runtime performance, binary and artifact sizes, dependency
overhead, resource cleanup, and CI/CD execution time. Use meaningful
benchmarks and avoid unreliable performance thresholds.

## Release validation

When a project uses dev, pre-prod, and prod:

- Perform development and automated testing on dev.
- Promote only fully validated candidates to pre-prod.
- Provide verified artifacts and manual testing instructions.
- Await explicit human approval before promoting to prod.

Clearly distinguish automated validation from functionality requiring manual
verification.

## Execution requirements

1. Inspect the project architecture and select applicable checks from the
   testing scope.
2. Create or improve CI/CD workflows implementing those checks on the
   development branch.
3. Generate and validate real artifacts as described above.
4. Run the continuous debugging loop until checks pass or a blocker is proven.
5. Optimize applicable measures with meaningful benchmarks.
6. Never publish a production release or promote to prod without explicit
   approval.

## Error handling

- If a workflow or test fails, retrieve the complete log, identify the first
  causal error, and read error-docs-lookup before editing. Open official
  versioned documentation before applying a fix.
- Use issue-research and debug-and-fix for defects. Add regression coverage,
  push the repair, and rerun CI/CD.
- Retry only on proven transient infrastructure failures.

## Security considerations

- Never expose credentials, tokens, or SSH private keys in workflow files or
  logs.
- Use repository secrets for authenticated steps; do not inline secrets.
- Secret scanning results are findings to investigate, not credentials to
  commit.
- Run required builds and tests through the project CI. Use the cloud and CI rules in the active instructions to
  verify access to the configured provider and target.

## Completion and reporting

Report the checks selected, the workflow files created or changed, artifact
SHAs, versions, and checksums, test results, performance measurements, failure
and repair SHAs, and whether all mandatory checks passed or a blocker remains.
