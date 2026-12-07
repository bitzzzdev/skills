---
name: stack-rules
description: >
  Researches and tracks the latest stack conventions for any project:
  current dependency versions, deprecated deps and their replacements,
  new ways of developing, new syntax/format conventions, and upstream
  changes. Use this skill before writing or editing any code, configuring
  any dependency, or starting work in a new or existing project. Always
  on - runs on every substantive task.
---

## Check for skill folder updates

Before applying this skill, check whether the skill folder has updates:

1. Identify the directory where this skill is installed, such as the active repository or the agent's user-level skills directory.
2. If the folder is inside a Git repository, run `git status --short --branch` from that directory, or run `git -C <skill-folder> status --short --branch` from elsewhere.
3. When network access is available, run `git -C <skill-folder> fetch --dry-run`. Pull available updates before proceeding. If the folder is not inside a Git repository, use the current installed files and report that no upstream check was available.

# Stack Rules

Stack Rules governs how an agent researches and applies current conventions
for any workspace. Before writing or editing any code, configuring any
dependency, or starting work in a new or existing project, the agent must
research the current state of the stack: what versions are current, what
has been deprecated, what alternatives exist, what new syntax or formats
are recommended, and what has changed since the project last touched the
code.

This skill applies to every project, every language, every dependency, and
every task. It is always on.

## Why this matters

Dependencies, languages, frameworks, and tools change faster than training
data. A version that was current six months ago may be deprecated today. A
syntax that was correct last year may be invalid now. Working from memory
or from the project's existing (possibly outdated) code leads to broken
builds, security vulnerabilities, and technical debt that compounds.

Every session must re-verify the current state before writing code.

## 1. Inspect the current project

Before researching anything, read what is already in the project:

- Read `package.json`, `requirements.txt`, `Cargo.toml`, `go.mod`,
  `build.gradle*`, `gradle.properties`, `pubspec.yaml`, `mix.exs`,
  `Cargo.toml`, `composer.json`, or the project's package manifest.
- Read the lockfile: `package-lock.json`, `pnpm-lock.yaml`,
  `yarn.lock`, `poetry.lock`, `Cargo.lock`, `go.sum`, `Gemfile.lock`, etc.
- Read any existing version pins, `.nvmrc`, `.python-version`,
  `.terraform-version`, etc.
- Read the project README for stated version requirements.
- Note which dependencies are pinned, which use ranges (e.g. `^1.2.3`),
  and which are unpinned.

Record the current state before making any changes.

## 2. Research current versions

For every dependency the project uses (direct and transitive where
relevant), check the current version:

- Search the official package registry: npm, PyPI, crates.io, Go module
  proxy, Maven Central, RubyGems, Packagist, Hex, etc.
- Check the official project homepage and README for the latest version.
- Check the project's release notes and changelog for breaking changes.
- Check if the installed version is the latest, a minor behind, a major
  behind, or deprecated.

Record: package name, installed version, latest version, release date of
latest, and whether the installed version is current or outdated.

## 3. Check for deprecation

For every dependency, check whether it is deprecated:

- Read the package's README, README.md, or package page for deprecation
  notices.
- Check the official documentation for deprecation announcements.
- Search the project's GitHub issues and discussions for deprecation
  announcements.
- Check if the package has been archived, moved, or superseded by a
  different package.
- Check if the language or framework version itself is deprecated.

Record: whether each dependency is deprecated, what replaced it, and when
the deprecation was announced.

## 4. Research alternatives

For any deprecated dependency, find replacements:

- Search the official documentation for recommended replacements.
- Check the deprecated package's README for migration guidance.
- Search GitHub issues and discussions for community recommendations.
- Check if there is a fork or successor project with more activity.
- Compare the replacement's version, maturity, and adoption.

Record: the deprecated package, the replacement, and why it was chosen.

## 5. Research new syntax and format

For every language and framework in use, check for new syntax or format
changes:

- Read the official documentation's "What's new" or release notes for
  the version range between what is installed and what is current.
- Check for new syntax, new keywords, new API signatures, new module
  structures, new configuration formats.
- Check for removed or deprecated syntax that no longer works.
- Check for new best practices that replace old ones.

Record: new syntax, new format, removed syntax, and what changes are
required in the project's code.

## 6. Record findings

Create or update `STACK-RULES.md` at the repository root (or update the
existing `RULES.md` if the project uses that format) with:

- Each dependency: name, installed version, latest version, status
  (current/outdated/deprecated), replacement if deprecated.
- Each language/runtime: current version, deprecated version, new syntax
  or format changes.
- Each framework: current version, deprecation status, new syntax or
  configuration format.
- Decisions made: what was kept, what was replaced, what was deferred
  and why.
- Date of last check and source URLs consulted.

## 7. Apply to code

Only after recording and verifying the current state:

- Update dependencies to current versions where safe and appropriate.
- Replace deprecated dependencies with their replacements.
- Update code to use new syntax where the old syntax is deprecated or
  removed.
- Update configuration to match new formats.
- Add or update the full test suite in GitHub Actions on dev and verify the exact passing commit SHA. Never execute builds or tests locally.

Do not guess versions. Do not guess syntax. Do not assume the old way
still works. Every change must be verified against current documentation.

## Output template

When researching a workspace's stack, report:

- Project name and language/runtime.
- Each dependency: name, installed version, latest version, status
  (current/outdated/deprecated), replacement if deprecated.
- Each language/runtime: current version, deprecated version, new syntax
  or format notes.
- Each framework: current version, deprecation status, new syntax notes.
- Rules saved to: path to RULES.md or STACK-RULES.md.
- Decisions made: what was kept, what was replaced, what was deferred
  and why.
- Sources consulted: URLs actually read.

## Safety

Never put secrets, tokens, passwords, or private data in
`RULES.md` or `STACK-RULES.md`. Commit messages are permanent and public
in most repositories. Apply `credential-safety` before committing or
pushing.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's
skill set is still correct. Read any newly relevant skill's `SKILL.md`
and re-check the USE/SKIP decision. This keeps the skill loop closed so
no relevant skill is forgotten.

## Mandatory GitHub Actions only verification

All builds, installs, tests, type checks, lint checks, and runtime checks must run in GitHub Actions on the development branch. Never execute these checks locally. Push the changes to dev, watch the exact SHA with `ci-watch`, inspect every required job, and repair failures through new dev commits. When a check fails, use `error-docs-lookup` to open and read the current official online documentation before editing. GitLab is a synchronized content mirror and does not provide verification evidence.
