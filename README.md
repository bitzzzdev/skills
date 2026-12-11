# Shared AI Agent Skills

A collection of reusable skills, references, and scripts for coding agents.

GitHub `bitzzzdev/skills`, branch `dev`, is the source of truth. GitLab
`bitzzdev/skills` is a mirror.

## Default task behavior

Every substantive task starts with two skills:

- **agent-self-awareness** identifies the active model and harness. The model tier may increase research depth, but never lowers the correctness bar or the requested outcome.
- **skill-router** inventories all available skills and tags each one USE or SKIP with a reason. It reads the complete instructions for every relevant skill. It is the universal skill selector. **production-ready** is reserved for release readiness and production audits.

Other defaults are conditional:

- **human-writing** applies to all communication and project artifacts.
- **context-rich-commits** is used when starting work in an existing Git repository, committing, pushing, checkpointing, or handing off.
- **context-search** is used when resuming work or recovering prior agent decisions.
- **issue-research** and **debug-and-fix** are used for bugs, regressions, and unexpected behavior. **error-docs-lookup** is also used for build, toolchain, API, and runtime failures.
- **credential-safety** is used before commits, pushes, and releases.
- **deploy-checklist** is used before any deploy or promotion to a production branch. **testing-strategy** is used for tests and regression tests, **architecture** for decision records, **tech-debt** for refactoring priorities, **incident-response** for outages and postmortems, **standup** for progress summaries, and **skill-creator** when creating or changing a skill.

Model reasoning and provider settings are not modified by the skills.

## Skill inventory

| Skill | Purpose |
|---|---|
| agent-self-awareness | Detects the active model and harness, then sets an evidence-based research protocol. |
| skill-router | Inventories all skills and tags each USE or SKIP for every task. |
| issue-research | Searches project and upstream issue trackers, pull requests, discussions, and maintainer fixes. |
| andrej-karpathy-guidelines | Applies simplicity and surgical changes with an explicit behavior-preservation rule. |
| android-app-dev | Native Android development with Kotlin/Java, Compose, Gradle, and CI guidance. |
| base-package-tracker | Tracks upstream package releases and downstream integration impact. |
| bento-terminal-orchestration | Coordinates interactive agents in SSH terminals using tmux, Zellij, or Screen. |
| context-rich-commits | Preserves project context in commits, checkpoints, CI monitoring, and handoffs. |
| context-search | Recovers prior agent work and verifies it against the live repository. |
| credential-safety | Prevents credentials from entering commits and remote repositories. |
| debug-and-fix | Reproduces defects, finds root causes, fixes behavior, and verifies regression tests. |
| deep-research | Reconstructs feature behavior and integration context when porting or adapting code. |
| error-docs-lookup | Reads current official online documentation before fixing toolchain, syntax, API, and build failures. |
| stack-rules | Researches current dependency versions, deprecated packages, alternatives, syntax, formats, and upstream changes. |
| ci-watch | Monitors GitHub Actions for the exact development commit after every push. |
| cli-cicd-test | Tests launch behavior, public functions, commands, flags, and combinations in GitHub Actions. |
| ci-cd-build-only | Efficient CI/CD build validation and artifact generation without comprehensive testing. |
| ci-cd-maximum-testing | Comprehensive automated CI/CD testing, debugging, optimization, and integration validation. |
| google-seo-skill | Applies Google's official SEO guidance to public websites intended to rank. |
| human-writing | Keeps communication and project writing factual and natural. |
| iris-shaderpack-dev | Develops and debugs Iris and OptiFine-compatible Minecraft shaderpacks. |
| minecraft-fabric-mod | Develops Minecraft Java mods using Fabric and Loom. |
| parallel-agent-orchestration | Splits independent work across subagents and background processes safely. |
| persistent-goal-execution | Preserves the complete objective through retries, waits, and context changes. |
| ponytail | Keeps implementation simple without dropping required behavior or verification. |
| ponytail-audit | Audits a repository for bugs, security, scaling, tests, performance, and verified dead code. |
| ponytail-debt | Tracks deliberate shortcuts and their revisit conditions. |
| ponytail-gain | Displays published Ponytail benchmark results without inventing project savings. |
| ponytail-help | Explains Ponytail levels and companion skills. |
| production-ready | Coordinates release readiness, documentation, legal review, audits, and CI. |
| code-review | Reviews changes for security, performance, correctness, and accidentally deleted behavior. |
| documentation | Writes READMEs, API docs, runbooks, architecture docs, and onboarding guides. |
| system-design | Designs systems, APIs, data models, and service boundaries with explicit trade-offs. |
| architecture | Creates and evaluates architecture decision records with explicit options and consequences. |
| deploy-checklist | Verifies release readiness for the exact commit, with rollback triggers decided in advance. |
| incident-response | Runs triage, status updates, mitigation, and a blameless postmortem. |
| skill-creator | Creates, tests, improves, and packages skills, and tunes skill descriptions. |
| standup | Builds a standup update from real activity without inventing work. |
| tech-debt | Finds, scores, and plans the repayment of technical debt without deleting live behavior. |
| testing-strategy | Designs test plans and regression tests and reports the real results. |
| skill-recall | Keeps the selected skills in force mid session with a state file, checkpoints, and an optional background timer or watcher. |
| systematic-issue-sweep | Finds related instances of a defect pattern and adds recurrence guards. |
| threejs-awwwards-site | Builds Three.js and WebGL sites with scroll choreography and performance fallbacks. |
| website-layout-replicator | Recreates a reference layout using the project's own content and assets. |
| workspace-rules | Guides an agent to create, read, and commit a workspace-specific rules file named RULES.md at the repository root. |
| modrinth-rules | Guides an agent to check a Minecraft mod project against Modrinth's Content Rules and Terms of Use before publishing, with a focus on generative AI usage. |
| cli-cicd-test | Guides an agent to test a CLI or software project on CI/CD: ensure the software launches, run every exported or public function, and exercise function combinations. |

The original upstream Karpathy and Ponytail source files are retained with their attribution and license details. Local adaptations are documented separately from the upstream snapshots.

## Install

Clone the development branch and run the installer:

    git clone --branch dev https://github.com/bitzzzdev/skills.git
    cd skills
    ./install.sh

Include personal skills (such as bitzzdev) with:

    ./install.sh --personal

The installer copies every standard skill into the supported agent skill
directories. Personal skills are excluded unless `--personal` is given:

    ./install.sh            # standard skills only
    ./install.sh --personal # standard skills plus personal skills
    ./install.sh --everything /path/to/project   # skills + personal + rules + MCP + shell + plugins

On each run, it removes the existing installed copy of each repository skill
and copies the current version again. This refreshes installed skills after a
`git pull`. Unrelated skills are left untouched. Local edits inside managed
skill folders are overwritten. Use `./install.sh --dry-run` to preview the
replacements and copies.

| Agents | User skill directory |
|---|---|
| OpenCode, Codex, Cursor, Gemini CLI, GitHub Copilot CLI | ~/.agents/skills/ |
| Claude Code | ~/.claude/skills/ |
| Kiro | ~/.kiro/skills/ |

## Install from any workspace with `devsk`

The `devsk` binary initializes any directory as a skills workspace without
running `install.sh` from the skills checkout. Seed it once from a skills
repository checkout, then run `devsk init` from any project directory:

    cd /path/to/skills && ./devsk seed
    cd /path/to/my/project && devsk init

`devsk init` installs every skill (standard and personal), the shared agent
rules, the MCP server and per-agent client configs, the shell helpers, the
OpenCode plugin, and the native prompt hooks into the current directory (or
the path you pass as an argument). It also registers the directory as a
persistent workspace so future `./install.sh` runs refresh its instructions.

    devsk init               # current directory
    devsk init /other/project
    devsk --repo /opt/skills init ~/my-project   # custom skills checkout

Seed once:

    ./devsk seed             # copy this checkout to ~/.local/share/devsk/skills

The skills checkout used by devsk lives at `DEVSK_REPO` (default
`~/.local/share/devsk/skills`). Set `DEVSK_REPO` to a different checkout if
needed. `devsk` is installed to `~/.local/bin/devsk`; add that directory to
`PATH` if it is not already.

## Install the OpenCode live-update plugin

Install the OpenCode V2 skills watcher alongside the normal shared-skill installation:

    ./install.sh --opencode-plugin

This copies the plugin package into OpenCode's global plugin discovery
folder, ~/.config/opencode/plugins/agent-skills-sync/, or the matching
$XDG_CONFIG_HOME/opencode/plugins/ location. It records the absolute path
to this skills checkout so the plugin can monitor GitHub dev without
manually editing opencode.json or setting AGENT_SKILLS_REPO.

Use ./install.sh --dry-run --opencode-plugin to preview the operation.
Run the flag again after pulling plugin updates to refresh the installed
package. Restart OpenCode if it does not load the new plugin automatically.
See opencode-plugin/README.md for behavior and manual configuration details.

## Rules on every prompt

Workspace installation writes the same common rules directly into
`AGENTS.md`, Claude Code's `CLAUDE.md`, and every other client instruction
file. The common rules cover skill selection, provider access, CI, and
mirror verification. Client-specific instructions stay in their own files.
Claude Code loads `CLAUDE.md` as project memory.

For local Codex and Claude Code on macOS or Linux, register the workspace,
install the personal skill if desired, and enable the native prompt hooks:

    ./install.sh --all /path/to/project --personal --prompt-hooks

The flag adds a `UserPromptSubmit` entry to Codex's `hooks.json` and Claude
Code's `settings.json`, preserving other settings and hooks. It respects
`CODEX_HOME` and `CLAUDE_CONFIG_DIR`. Start a new session and review and trust
the hook in Codex with `/hooks`. The hook reads the shared prompt context from
this checkout, so keep the checkout at the installed path. To remove it,
delete the entry whose command reads `agent-instructions/prompt-context.json`.

OpenCode uses the same context with `--opencode-plugin`. Other clients use
their normal workspace instruction discovery. When MCP is connected, the
instructions and hooks ask the client to load the current rules and catalog
before substantive work. Each client decides when to call its MCP tools.

### Connect the shared skills MCP server

  Run `devsk init` (or `./install.sh --mcp`) to install the MCP server and write
  per-agent client configs for Codex, OpenCode, Claude Code, and Aider, plus
  snippets for Kilo Code and Pi CLI. To wire it up manually instead, use `uv`:
  
  With `uv` installed, run these commands from the shared skills checkout.
  Register the server once for each client you use:
With `uv` installed, run these commands from the shared skills checkout.
Register the server once for each client you use:

```bash
repo="$(pwd -P)"
codex mcp add shared-skills -- uv run --with-requirements "$repo/mcp-server/requirements.txt" python "$repo/mcp-server/server.py"
claude mcp add --transport stdio --scope user shared-skills -- uv run --with-requirements "$repo/mcp-server/requirements.txt" python "$repo/mcp-server/server.py"
```

For other MCP clients, use a local stdio server with the same command and
arguments. Add `--personal` after `server.py` to expose personal skills
such as `bitzzdev` to that client. The default catalog contains standard
skills. Verify the connection with `codex mcp list` or `claude mcp list`,
then start a new session.

The server offers `load_task_context` for automatic routing, `read_skill`
for a selected `SKILL.md` or its text references, and the `apply_skills`
prompt for clients that offer a prompt picker. It reads the current checkout
on request. Its resources are `skills://shared/rules`,
`skills://shared/catalog`, and `skills://shared/library/{name}`. The server
runs locally over stdio and reads instruction files. Remote access and CI
continue to use the project's authenticated CLI or connector.

Edit the common rules in `agent-instructions/AGENTS.md`, then run
`python3 scripts/sync_agent_rules.py` before committing. The installer
refreshes the updated rules in each registered workspace.

## Install project instructions

Register a project workspace once:

    ./install.sh --workspace /path/to/project

Omit the path to register the current working directory:

    ./install.sh --workspace

The installer writes a persistent registry to
`${XDG_CONFIG_HOME:-$HOME/.config}/agent-skills/workspaces.json`.
The registry stores canonical workspace paths, not project contents or credentials.
On every later run of `./install.sh`, the installer refreshes the managed
instruction sections in every registered workspace before refreshing the
user-level skill copies. This also happens after pulling newer skills from
GitHub. Registering another workspace refreshes all registered workspaces.

Install or refresh workspace instructions and user-level skills in one command:

    ./install.sh --all /path/to/project

Preview changes without registering new paths or writing files:

    ./install.sh --workspace /path/to/project --dry-run
    ./install.sh --dry-run

List or unregister saved workspaces:

    ./install.sh --list-workspaces
    ./install.sh --forget-workspace /path/to/project

Unregistering a workspace does not delete its instruction files. Missing
registered directories are skipped and retained in the registry so a
temporarily disconnected or mounted workspace is not silently forgotten.
The registry is user-local and should not be committed to project repositories.

### Workspace instruction files

The installer copies dedicated root supplements into each project:

- `AGENTS.md`: shared bootstrap for Codex, OpenCode, Kiro, and compatible agents.
- `OPENCODE.md`, `CODEX.md`, `COPILOT.md`, `CURSOR.md`, and `KIRO.md`: agent-specific supplements.
- `CLAUDE.md` and `GEMINI.md`: native project context files.

It also installs each agent's native instruction entry point:

| Agent | Native workspace instruction |
|---|---|
| OpenCode | `AGENTS.md` |
| Codex | `AGENTS.md` |
| Claude Code | `CLAUDE.md`, with `@AGENTS.md` import |
| Gemini CLI | `GEMINI.md` |
| GitHub Copilot | `.github/copilot-instructions.md` and `AGENTS.md` |
| Cursor | `.cursor/rules/shared-skills.mdc` and `AGENTS.md` |
| Kiro | `.kiro/steering/shared-skills.md` and `AGENTS.md` |

The native entry points contain the shared rules in full. The optional root
supplements carry the same rules and additional client-specific notes.

Missing files are created. Existing files are preserved and receive a managed
section. Later runs replace only the section between the shared-skills markers,
leaving project-specific text outside it untouched. Required Cursor and Kiro
frontmatter is merged without deleting unrelated keys. Symlink destinations
and a symlinked registry are rejected.

The workspace files instruct agents to synchronize the shared skills,
inventory all skills, select USE or SKIP with reasons, and read every selected
`SKILL.md` plus mandatory references in full. They cannot guarantee compliance
if an agent ignores project instructions. Confirm discovery in the active
agent's loaded-instructions view.

## Repository workflow

- Work on dev or a feature branch.
- Read the current checkpoint and Git history before editing.
- Use skill-router for USE/SKIP selection. Do not use production-ready as a universal router.
- For defects, research issue trackers and maintainer fixes before implementing a behavior-preserving repair.
- Keep the complete feature and its registration points. Never delete a failing component merely to make a build pass.
- Routine commits and pushes to dev are pre-authorized. Push completed work without asking, then monitor GitHub Actions for the exact pushed SHA.
- On every CI failure, read error-docs-lookup, search the web for the specific error, open official versioned documentation, fix the root cause, push the repair, and repeat the CI watch.
- Run project checks in GitHub Actions, not locally.
- Walk deploy-checklist, then promote to the production branch only after required CI passes and the user has explicitly authorized that target.
## Personal skills

The bitzzdev skill records the maintainer's personal Git identities,
authentication preferences, repository conventions, and development workflow.
It is a personal skill: it is never installed by default and is excluded from
the standard skill distribution. Install it explicitly:

    ./install.sh --personal

This installs every standard skill plus bitzzdev. Personal skills are never
installed implicitly, and the --personal flag controls installation only; it
never changes repository visibility. No credentials, tokens, or SSH private
keys are stored in personal skill files. The router loads `bitzzdev` for
repository work once installed. It checks both personal namespaces for a
verified counterpart and synchronizes the authorized development commit to
each writable mirror. It uses the repository's own CI and branch rules.

## Validation

The GitHub Actions workflow runs skill validation, Python compilation, writing scanner tests, changed-file checks, shell syntax checks, installer tests, and sync tests on Python 3.12 and 3.15. It uses the current checkout and setup-python actions with a pinned PyYAML dependency.

## OpenCode live skills update watcher

The `opencode-plugin/` directory contains a V2 server plugin that checks the
local shared skills clone against GitHub `bitzzzdev/skills` branch `dev`.
When remote commits are missing locally, it interrupts active OpenCode
sessions and submits an update prompt. Idle sessions receive the notice with
their next user prompt. The plugin does not modify the local repository.

Install it globally with `./install.sh --opencode-plugin`. The installer
records this checkout's absolute path for the plugin, so no manual
`repositoryPath` setting is needed. The default polling interval is 120
seconds. See [opencode-plugin/README.md](opencode-plugin/README.md) for manual
configuration and plugin behavior.

## License

See LICENSE.


## Mandatory project workflow

Before code changes, use `stack-rules` to research current stack versions,
deprecated dependencies and replacements, new syntax and formats, and
upstream changes. When an error occurs, use `error-docs-lookup` and read the
actual official online documentation.

All builds, installs, tests, type checks, lint checks, and runtime checks run
in GitHub Actions on dev, never locally. Use `ci-watch` after every push and
`cli-cicd-test` for software behavior tests. GitLab is a synchronized
repository mirror, not CI validation evidence.
