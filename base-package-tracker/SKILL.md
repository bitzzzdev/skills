---
name: base-package-tracker
description: Tracks upstream package releases and downstream integration impact.
---

# Base Package Tracker

Track releases of upstream packages that this project depends on, such as
Chromium, frameworks, libraries, and build tools. Record the version change,
the upstream evidence, affected integration points, and the work needed to
adopt the update.

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

## Workflow

1. Identify the package and the version currently used by the project. Read
   the package manifest, lockfile, build configuration, and existing update
   notes.
2. Check the upstream release source: official release notes, tags, changelog,
   migration guide, and relevant issue tracker.
3. Record the old and new versions, release date when published, support
   window, breaking changes, security fixes, and required runtime changes.
4. Search the project for the package's public APIs, configuration, build
   hooks, generated assets, and compatibility assumptions.
5. Classify each impact as compatible, migration required, blocked, or not
   applicable. Link every finding to the upstream source and affected project
   path.
6. Create concrete migration and regression-test tasks. Do not update the
   dependency automatically unless the user requested an update.
7. After an approved update, run focused tests, the relevant full test suite,
   and build checks. Record exact commands and results.
8. Update the project changelog and progress notes. Use
   `context-rich-commits` when recording or pushing the work.

## Tracking record

For each tracked package, record:

- Package name and upstream project URL.
- Current project version and latest verified upstream version.
- Upstream release date and source links.
- Breaking changes, deprecations, security fixes, and support changes.
- Affected files, APIs, configuration, and integration behavior.
- Required migration steps and regression coverage.
- Adoption status and the next review trigger.

## Rules

- Verify versions against upstream sources. Do not infer a release from a
  package registry cache or an unrelated fork.
- Separate upstream facts from project-specific impact analysis.
- Do not claim compatibility until the affected integration points have been
  checked and relevant tests have passed.
- Do not silently upgrade, downgrade, or replace dependencies.
- Preserve existing project changes and follow branch, credential, and
  production approval rules.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
