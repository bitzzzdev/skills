# Stack Rules

Last checked: 2026-12-07

## CI runtime

| Component | Selected version | Reason |
|---|---:|---|
| Python compatibility baseline | 3.12 | Existing scripts and CI baseline remain supported |
| Latest Python test target | 3.15.2 | Latest stable Python release on the check date |
| PyYAML | 6.0.4 | Latest PyPI release, pinned for repeatable CI |
| actions/checkout | v7.0.1 | Latest upstream release |
| actions/setup-python | v7.1.0 | Latest upstream release |

The GitHub Actions matrix tests Python 3.12 and 3.15. All validators,
compilation checks, writing scanner tests, shell syntax checks, installer
tests, and sync tests execute in GitHub Actions on dev. No build or test
commands run locally.

## Compatibility and migration notes

- Python 3.12 is in security-fix-only maintenance. Keep it as a compatibility
  target while testing the newest stable Python line separately.
- Python 3.15 is the latest stable feature release. The project scripts use
  standard-library functionality and are tested against both runtime lines.
- PyYAML is the validator's only third-party Python dependency. Pin 6.0.4
  instead of installing an unbounded latest release on every run.
- actions/checkout v7 and actions/setup-python v7 use the Node 24 action
  runtime. GitHub-hosted runners provide the required runtime support.
- checkout uses fetch-depth 0 because the changed-file writing check compares
  the pushed commit with its parent or pull request base.
- Git 2.56.1 still defaults new repositories to the `master` initial branch.
- Remote source selection prefers commit ancestry over commit timestamps because
  Git timestamps can tie or be skewed. Timestamps are only a fallback for
  diverged histories.
  Bare test remotes must explicitly use `git init --bare --initial-branch=main`
  or their HEAD can point at a nonexistent branch after the worktree is renamed.
- GitLab CI is disabled. GitLab remains a synchronized content mirror; GitHub
  Actions is the only build and test authority.

## Sources

- Python release index: https://www.python.org/downloads/
- PyYAML releases: https://pypi.org/project/PyYAML/
- actions/checkout releases: https://github.com/actions/checkout/releases
- actions/setup-python releases: https://github.com/actions/setup-python/releases
- actions/setup-python usage and runner requirements:
  https://github.com/actions/setup-python
- GitHub Actions workflow syntax and permissions:
  https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
