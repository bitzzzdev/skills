# OpenCode Agent Skills Sync

Every user prompt receives the shared rules and skills reminder from
`agent-instructions/prompt-context.json` in the configured skills checkout.
The reminder routes task-specific reading through the active workspace instructions and the shared-skills MCP server, when connected. Update and CI notifications also retain their existing behavior.


This OpenCode V2 server plugin watches the shared skills repository's GitHub
development branch. When the local clone falls behind, it interrupts active
OpenCode sessions and submits an update prompt. Idle sessions receive the
same notice at the start of their next user prompt.

The plugin does not pull, merge, rebase, reset, or overwrite the skills
repository. It detects the update and asks the active session to synchronize
the repository while preserving local work.

## Requirements

- OpenCode with the V2 plugin API and the `@opencode/plugin` 2.4.6 API.
- Git available on PATH.
- A local clone of `https://github.com/bitzzzdev/skills.git`.
- The local clone must have an `origin` pointing to the GitHub source or
  the GitLab mirror, and a local `dev` branch.

## Install with the shared-skills installer

From the root of the shared skills repository, run:

```sh
./install.sh --opencode-plugin
```

The installer copies this package to the OpenCode global plugin directory:

- ~/.config/opencode/plugins/agent-skills-sync/
- $XDG_CONFIG_HOME/opencode/plugins/agent-skills-sync/ when XDG_CONFIG_HOME is set to an absolute path

OpenCode automatically discovers package directories in this location. The
installer records the absolute skills repository path in a managed metadata
file beside the plugin, so no manual opencode.json edit or environment
variable is required. Re-run the flag after pulling plugin changes to refresh
the installed copy. Use ./install.sh --dry-run --opencode-plugin to preview.

The flag is additive: it also performs the installer's normal skill and
registered-workspace refresh. It can be combined with --all or --workspace.

## Install from a local checkout

Add the plugin directory to the OpenCode configuration file. Use the actual
absolute path to this repository and its local skills clone:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": [
    {
      "package": "/absolute/path/to/skills/opencode-plugin",
      "options": {
        "repositoryPath": "/absolute/path/to/skills",
        "branch": "dev",
        "intervalSeconds": 120
      }
    }
  ]
}
```

You can omit `repositoryPath` when the current OpenCode project is itself the
skills repository. You can also set `AGENT_SKILLS_REPO` in the environment
instead of configuring the path in OpenCode.

Restart OpenCode after adding the plugin. Confirm that its startup log contains
the `agent-skills-sync` watcher message.

## Behavior

- Checks GitHub `bitzzzdev/skills` branch `dev` at startup and on a timer.
- Defaults to a 120 second interval. The configured interval is clamped to
  30 seconds through 3600 seconds.
- Fetches the remote branch into the plugin-owned
  `refs/agent-skills-sync/dev` reference. It does not change the checked-out
  branch, index, or working tree.
- Compares the local `dev` branch with the fetched remote commit using Git
  ancestry, so local commits ahead of the remote do not create false alerts.
- Checks the current OpenCode location for active sessions.
- Interrupts active sessions, waits for them to stop, then submits an
  explicit update prompt with the local and remote commit IDs.
- Prepends the update prompt to the next user message in idle sessions.
- Tracks notifications by session and remote commit, avoiding repeated
  prompts for the same update.
- Stores pending update state in OpenCode plugin storage so it survives a
  plugin reload.

## CI watcher

- Watches GitHub Actions for the shared skills repository `dev` branch at each
  poll, at most once every 5 minutes, to stay within GitHub's unauthenticated
  API rate limit.
- Only GitHub Actions in `bitzzzdev/skills` is the CI source; GitLab is a
  mirror and is never consulted for CI status.
- Detects when a completed run changes from green to red.
- Interrupts active sessions and sends a CI failure prompt naming the run,
  commit, branch, URL, and failing job.
- Prepends the CI failure notice to the next user message in idle sessions.
- Tracks notifications by session and CI run ID, avoiding repeated prompts for
  the same failing run.
- Stores the last seen run and conclusion in plugin storage so it survives a
  reload and does not re-alert for an already-seen red run.
- Clears the pending failure when a later run completes successfully.
- The injected CI prompt tells the session to stop pushing to dev while CI is
  red, read the failing job logs, use error-docs-lookup, debug-and-fix,
  issue-research, systematic-issue-sweep, testing-strategy, and code-review,
  fix on dev, push to dev, watch the exact SHA until CI passes, and promote to
  main only after CI passes and deploy-checklist is complete.

The injected prompt tells the session to stop using stale instructions,
inspect local changes, fetch GitHub `dev`, preserve work, refresh installed
skills, rerun skill-router, update skill-recall, and resume the original task.
It explicitly forbids destructive synchronization and production promotion.

## Options

| Option | Default | Description |
|---|---:|---|
| `repositoryPath` | Auto-detect | Absolute or home-relative path to the local skills clone |
| `branch` | `dev` | Local and remote branch to compare |
| `intervalSeconds` | `120` | Poll interval, clamped to 30 through 3600 seconds |

The remote source is intentionally fixed to GitHub
`https://github.com/bitzzzdev/skills.git`. GitLab is accepted only as the
clone's configured origin, not as the update source.

## Development

```sh
bun install --no-save
bun run test
bun run typecheck
```

The repository GitHub Actions workflow runs the same tests and type check.
The tests cover ancestry comparison, session activity detection, prompt
construction, and the interrupt, wait, and prompt sequence. No test command
is run during plugin startup.

## Limitations

- The plugin requires the local shared skills clone. A copied user-level
  skills directory is not enough because it has no Git history to compare.
- If the local `dev` branch is missing, the repository is dirty, or the
  histories have diverged, the prompt asks the session to inspect and resolve
  the state without discarding work. The plugin never performs that repair.
- Active sessions are interrupted at the next poll after an update is detected.
  Idle sessions are not awakened automatically.
- OpenCode must be running for checks to occur. This is not a background
  operating-system service.
- The plugin uses OpenCode's public V2 session, prompt, and event APIs. It does
  not edit OpenCode configuration. Run `./install.sh --opencode-plugin` from
  the shared skills repository to install it globally.
