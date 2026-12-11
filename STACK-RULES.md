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


## OpenCode live skills watcher

Last checked: 2026-12-08

| Component | Selected version | Reason |
|---|---:|---|
| OpenCode plugin SDK | 2.4.6 | Current V2 Promise plugin API used by the server plugin |
| TypeScript | 7.0.2 | Current stable compiler used for plugin type checking |
| @types/node | 26.6.11 | Node built-in declarations for child_process, path, os, and util |
| oven-sh/setup-bun | v2.2.0 | Current setup action release used by GitHub Actions |

The plugin uses the public OpenCode V2 Promise API. It registers a prompt
admission hook, checks active sessions through the session list API, and uses
the public session interrupt, wait, and prompt methods. It does not use
private OpenCode internals or edit the user's configuration.

Git checks use `execFile` with argument arrays, not a shell command string.
The remote branch is fetched into a plugin-owned reference,
`refs/agent-skills-sync/dev`. The checked-out branch, index, and working tree
are not modified by the watcher.

Sources:
- OpenCode plugin overview: https://opencode.ai/docs/build/plugins/
- OpenCode server plugin API: https://opencode.ai/docs/build/plugins/server/
- OpenCode plugin API source: https://github.com/anomalyco/opencode/tree/dev/packages/plugin
- OpenCode session API: https://opencode.ai/docs/build/api/
- OpenCode plugin package: https://www.npmjs.com/package/@opencode/plugin
- TypeScript releases: https://www.npmjs.com/package/typescript
- Node type definitions: https://www.npmjs.com/package/@types/node
- Bun setup action releases: https://github.com/oven-sh/setup-bun/releases


## OpenCode global plugin installation

Last checked: 2026-12-08

- OpenCode V2 discovers plugin package directories under
  `~/.config/opencode/plugins/` and under
  `$XDG_CONFIG_HOME/opencode/plugins/` when XDG_CONFIG_HOME is set.
- A local plugin package directory with a `package.json` name and exports
  entry is loaded through its declared package exports. The global plugin
  directory is discovered automatically, so the installer does not need to
  edit `opencode.json(c)`.
- OpenCode supplies `@opencode/plugin` at runtime for local plugin loading.
  The package must use an SDK version compatible with the installed OpenCode
  release. This repository currently pins SDK 2.4.6 for development and CI.
- The installer places the package at
  `plugins/agent-skills-sync` and writes a managed repository-path marker
  into that package. The plugin reads this marker when explicit options and
  `AGENT_SKILLS_REPO` are absent.
- Re-running `./install.sh --opencode-plugin` replaces only the installer-
  managed package. An unrelated directory or symlink at the target path is
  never overwritten.
- Official sources:
  - https://opencode.ai/docs/plugins/
  - https://opencode.ai/docs/build/plugins/
  - https://opencode.ai/docs/config/


## Prompt hook interfaces

Codex and Claude Code both accept `hookSpecificOutput.additionalContext` on
`UserPromptSubmit`. I kept the OpenCode 2.4.6 session prompt hook and used
the same JSON context for each client. The new installer uses the Python
standard library and keeps the Python 3.12 baseline.

- Codex hooks: https://developers.openai.com/codex/hooks/
- Claude Code hooks: https://code.claude.com/docs/en/hooks
- OpenCode plugins: https://opencode.ai/docs/plugins/
- GitHub CLI auth: https://cli.github.com/manual/gh_auth_status
- GitLab CLI auth: https://docs.gitlab.com/cli/auth/status/
- Vercel CLI auth: https://vercel.com/docs/cli/whoami


## Shared skills MCP server

The local stdio server uses the official Python MCP SDK 2.3.0 and the
existing PyYAML 6.0.4 pin. The dependencies are isolated from installation
of the Markdown instructions. Python 3.12 runs the wire-level CI check.

- SDK tag: https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0
- Package version: https://pypi.org/project/mcp/2.3.0/
- Protocol transport: https://modelcontextprotocol.io/specification/2025-11-25/basic/transports
- Codex MCP configuration: https://developers.openai.com/codex/mcp/
- Claude Code MCP configuration: https://code.claude.com/docs/en/mcp
