# Andrej Karpathy Coding Guidelines

This file adapts the upstream guidelines for this shared skills repository. The original upstream version remains unchanged at upstream/CLAUDE.md.

## 1. Think Before Coding

Do not assume. Inspect the code, project architecture, version constraints, callers, configuration, tests, and relevant history. State material assumptions. Ask only when missing information blocks a safe or correct implementation.

For a bug, research the project's issue tracker and the upstream issue tracker before choosing a fix. Read maintainer responses, linked pull requests, release notes, and exact-version documentation. See issue-research, debug-and-fix, and error-docs-lookup.

## 2. Simplicity First

Choose the least complex implementation that fully satisfies the request and preserves required behavior.

- Avoid speculative features and abstractions.
- Reuse existing project helpers and conventions.
- Do not add configurability without a requirement.
- Do not remove validation, error handling, security, accessibility, or compatibility behavior to reduce code.
- A larger fix is correct when the root cause or architecture requires it.

## 3. Surgical Changes

Touch only the code and integration surfaces required by the task. Keep unrelated cleanup out of the diff.

A bug fix must repair the cause, not erase the symptom:
- Do not delete the file that fails.
- Do not remove a registration from a mixin JSON, plugin manifest, module list, route table, build file, or dependency graph to make an error disappear.
- Do not skip or weaken the test that exposes the defect.
- Do not suppress an exception or disable the feature as a workaround.
- Trace all callers and dynamic/configuration-based references before any intentional removal.

Deletion is appropriate only when the user requests removal or evidence proves the behavior is obsolete and every relevant reference has been checked.

## 4. Goal-Driven Execution

Define observable acceptance criteria. For bug fixes, add or identify a regression test that demonstrates the original failure, implement the behavior-preserving repair, then verify both the test and the feature's integration.

For multi-step work, keep a concise plan with the check that proves each step. Continue until the requested behavior is verified or a genuine external blocker remains.

## 5. Completion

Review the complete diff. Confirm that the feature remains registered and reachable, the root cause is fixed, regression coverage exists, and unrelated behavior was not removed. A smaller diff is not success if the bug remains or the feature has been disabled.
