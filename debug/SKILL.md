---
name: debug
description: Runs a structured debugging session that reproduces, isolates, diagnoses, and fixes a problem. Use for an error message or stack trace, "works in staging but not prod", "broke after the deploy", or behavior that diverges from expected when the cause is unclear. Always run together with debug-and-fix, issue-research, and error-docs-lookup.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Debug

Run a structured debugging session to find and fix issues systematically. This skill gives the report structure. `debug-and-fix` owns the fix rules, so read `debug-and-fix/SKILL.md` first. For build, compile, lint, install, test, or CI failures, `error-docs-lookup` must also be read before any edit. Use `issue-research` to search the project's and upstream issue trackers.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `debug`.

## Steps

1. Reproduce
   - Understand the expected versus actual behavior.
   - Identify exact reproduction steps.
   - Determine scope: when it started and who is affected.
2. Isolate
   - Narrow down the component, service, or code path.
   - Check recent changes such as deploys, config changes, and dependency updates.
   - Review logs and error messages.
3. Diagnose
   - Form hypotheses and test each one.
   - Trace the code path, including callers, registration points, configuration, and manifests.
   - Identify the root cause, not the symptom, and state the evidence for it before editing.
4. Fix
   - Propose a fix with an explanation.
   - Make the smallest complete fix. It must keep the broken feature, its registrations, and its integrations working.
   - Consider side effects and edge cases.
   - Add a regression test that fails before the fix and passes after it.

## Do not fix by deleting

A fix is not valid if it makes the error disappear by removing the feature. Do not delete the failing file, remove a class from a registry or mixin configuration, disable a module, remove a route, drop a dependency, skip a test, or swallow an exception unless the user asked for the removal or evidence proves the code is obsolete and every static, dynamic, and configuration reference has been checked. A broken component is evidence of a bug in that component, not of a component that should not exist.

After the fix, run `systematic-issue-sweep` to look for the same pattern elsewhere.

## What to ask the user for

Any of these help:
- Error message or stack trace, copied exactly
- Steps to reproduce
- What changed recently
- Logs or screenshots
- Expected versus actual behavior

## Output

```markdown
## Debug Report: [Issue Summary]

### Reproduction
- Expected: [What should happen]
- Actual: [What happens instead]
- Steps: [How to reproduce]

### Root Cause
[Explanation of why the bug occurs, with the evidence and sources read]

### Fix
[Code changes or configuration fixes, and confirmation the feature still works]

### Prevention
- [Test to add]
- [Guard to put in place]
```

## When tools are connected

- Monitoring: pull logs, error rates, and metrics around the time of the issue, and list deploys that correlate.
- Source control: find recent commits and pull requests that touched the affected code paths.
- Project tracker: search for related bug reports, and create a ticket once the fix is identified.

## Production impact

When users are affected right now, run `incident-response` alongside this skill. Mitigate first, then find the root cause here and record both. Add the regression test with `testing-strategy`.

## Tips

1. Share error messages exactly. The exact text matters.
2. Mention what changed. Recent deploys, dependency updates, and config changes are top suspects.
3. Include context such as "works in staging but not prod" or "only affects large payloads".

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
