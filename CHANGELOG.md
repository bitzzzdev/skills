# Changelog

## Unreleased

### Added
- Added a local MCP server with shared rules, a skill catalog, skill references, and an apply_skills prompt.
- Put the common rules directly in CLAUDE.md and every other client instruction template, including GitHub, GitLab, and Vercel access checks.
- Added `--prompt-hooks` for Codex and Claude Code. OpenCode now uses the same shared context on each user prompt.
- Added bitzzdev, a personal skill covering Git identities, authentication preferences, repository conventions, and the dev/pre-prod/prod development workflow. It is installed only with `./install.sh --personal` and excluded from default installs.
- Added `./install.sh --personal` to install standard skills plus personal skills. Personal skills are detected by a `personal: true` frontmatter flag rather than a hardcoded installer list, so more personal skills can be added later.
- Added ci-cd-build-only, a skill for efficient CI/CD build validation and artifact generation without comprehensive testing.
- Added ci-cd-maximum-testing, a skill for comprehensive automated CI/CD testing, debugging, optimization, integration validation, and real artifact testing.
- Added installer coverage for default installation, `--personal` installation, repeated installation, and invalid argument handling.

- Added an OpenCode V2 server plugin that watches the authoritative GitHub skills branch and interrupts active sessions with a refresh prompt when the local clone falls behind. Idle sessions receive the notice with their next prompt.
- Added `./install.sh --opencode-plugin` to install or refresh the watcher in OpenCode's global plugin discovery directory without editing OpenCode configuration. The installer stores the local skills checkout path for the plugin.
- Added `./install.sh --mcp` to install the shared-skills MCP server into `~/.local/share/devsk/mcp` and write per-agent MCP client configs for Codex, OpenCode, Claude Code, and Aider, with snippets for Kilo Code and Pi CLI.
- Added `./install.sh --shell` to install the bash/zsh/fish skills sync helpers.
- Added `./install.sh --everything` to install skills (including personal), workspace rules, MCP server and client configs, shell helpers, OpenCode plugin, and prompt hooks in one command.
- Added the `devsk` binary (`~/.local/bin/devsk`) with `devsk init [PATH]`, which seeds a skills checkout once with `devsk seed` then installs everything into any workspace directory and registers it persistently.

### Changed
- Routed repository work through the installed bitzzdev skill to verify account, mirror identity, write access, and matching branch SHAs.
- Expanded cli-cicd-test from CLI-focused checks into a software-wide CI and functional testing workflow covering apps, websites, services, APIs, libraries, desktop and mobile software, and CLI tools.
- Made web research and official versioned documentation mandatory for every build, compile, syntax, type, lint, install, test, runtime, and CI failure.
- Clarified that routine development pushes and CI repair commits are pre-authorized. Agents must push without asking, watch the exact SHA, and continue fixing failures until required checks pass or an external blocker is established.
- Added a mid-session instruction refresh protocol so new user requirements replace stale plans at the next action boundary.

# Changelog

## Unreleased

### Changed
- Running `./install.sh` now refreshes the workspace instruction files for every previously registered project before updating user-level skills. Workspace paths are persisted in a user-local XDG config registry, with list and unregister commands.
- Expanded workspace installation with dedicated root supplements for OpenCode, Codex, GitHub Copilot, Cursor, and Kiro, alongside AGENTS.md, CLAUDE.md, and GEMINI.md. Native agent instruction entry points are installed in their recognized locations.
- Changed `install.sh` to replace and copy every repository skill into the shared, Claude Code, and Kiro skill directories on each run. Running it after `git pull` refreshes installed copies.


### Added
- Added workspace instruction templates and an installer mode for AGENTS.md, Claude Code, Gemini CLI, GitHub Copilot, Cursor, and Kiro. Existing project-specific text is preserved during refresh.
- Added modrinth-rules, a skill that guides an agent to check a Minecraft mod
  project against Modrinth's Content Rules and Terms of Use before publishing,
  with a focus on generative AI usage (Section 6 disclosure and prohibited
  content rules).
- Added cli-cicd-test, a skill that guides an agent to test a CLI or software
  project on CI/CD: ensure the software launches, run every exported or public
  function, and exercise function combinations.
- Merged debug into debug-and-fix: debug's reproduce-isolate-diagnose-fix steps,
  do-not-fix-by-deleting rule, and Debug Report output template were absorbed
  into debug-and-fix; debug was removed.
- Merged ponytail-review into code-review: ponytail-review's plain-English
  findings, Lean section, and Verdict output format were absorbed into
  code-review; ponytail-review was removed.
- Added workspace-rules, a skill that guides an agent to create, read, and
  commit a workspace-specific rules file named RULES.md at the repository root.
  It covers reading the rules before work, saving conventions and decisions to
  RULES.md, and committing and pushing the file to git.
- Added skill-router as the universal task-level skill inventory and USE/SKIP selector.
- Added issue-research for version-aware GitHub and GitLab issue, pull request, discussion, and maintainer-fix research.
- Added code-review, debug, documentation, and system-design, adapted from the Anthropic engineering plugin version 1.2.0. debug defers to debug-and-fix and code-review flags deleted features and registrations.
- Added skill-recall, which saves the skill-router decision to a state file, defines re-read checkpoints, and offers an optional background timer and watcher subagent that flag when a reminder is due.

- Added architecture, deploy-checklist, incident-response, standup, tech-debt, and testing-strategy, adapted from the Anthropic engineering plugin version 1.2.0. They complete the engineering set alongside code-review, debug, documentation, and system-design.
- Added skill-creator, adapted from the Anthropic skill-creator example under Apache License 2.0. The license and source are kept in the skill folder. It adds this repository's validator, catalog, router, and promotion steps.

### Changed in this release
- Updated skill-router with routing hints and baseline rows for the new skills, skill-recall with a promotion checkpoint, documentation with the matching document types, and system-design, code-review, and debug with cross references.
- Connected deploy-checklist to production-ready and AGENTS.md, and fixed a literal line break that merged two rows in the production-ready skill selection matrix.
- Made documentation, debug, code-review, and skill-recall part of the always-on baseline in skill-router and AGENTS.md.

### Changed
- Made model and harness awareness a default at the start of every substantive task.
- Clarified that minimal implementation means the least complex complete fix, not deleting broken features or integration points.
- Updated Karpathy and Ponytail guidance to require root-cause research, behavior preservation, and regression verification.
- Updated Android and Fabric workflows to allow local builds when toolchains are available while retaining GitHub Actions as remote CI verification.
- Restricted production-ready to release readiness instead of universal skill routing.
- Added the required skill-folder update and Git status checks to three skill entry points after GitHub Actions validation identified the omissions. The instructions now include the exact `git status` phrase required by the validator.

### Removed
- Removed token-optimizer and its configuration-mutating scripts, references, and CI tests. Agent reasoning and provider settings are no longer changed by this repository.

All notable changes to this project are listed here.
The format follows Keep a Changelog and the project uses Semantic Versioning.

## [Unreleased]

### Added

- Added `andrej-karpathy-guidelines` with the complete tracked upstream repository snapshot, including Claude Code instructions, Cursor rules, plugin manifests, portable skill, examples, and bilingual documentation.

- Added `bento-terminal-orchestration` with tmux bento layouts, per-worker TTY panes, Bash and Fish background job tracking, VPS resource guidance, and plain-TTY fallback rules.

- Added `parallel-agent-orchestration` with delegation contracts, task dependency planning, isolated concurrent writes, and tracked background command workflows.

- Added root `install.sh` to symlink every top-level skill into the shared `~/.agents/skills` directory for OpenCode, Codex, Cursor, Gemini CLI, and GitHub Copilot CLI, plus the Claude Code and Kiro skill directories. Added isolated installer tests and CI coverage.

- Added the six MIT-licensed Ponytail skills: `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, and `ponytail-help`. Recorded the upstream revision and retained its license in `ponytail/`.
- Added `agent-self-awareness` skill with guide (`SKILL.md`), model tier
  reference (`references/model-tiers.md`), quality gate reference
  (`references/quality-gates.md`), and a detection script
  (`scripts/detect_model.py`) that identifies the harness and model from live
  session data, environment, and config, then sets a research-first protocol
  when the model is not frontier class or cannot be identified.
- Added `context-search` skill with guide (`SKILL.md`), agent store reference
  (`references/agent-stores.md`), extraction guide
  (`references/extraction.md`), and a read-only discovery script
  (`scripts/find_agent_sessions.py`) that finds prior sessions from OpenCode,
  Codex, Claude Code, Antigravity, Gemini CLI, Muse, Aider, editor agents, and
  generic JSONL stores, then extracts a redacted brief.
- Added `systematic-issue-sweep` skill with guide (`SKILL.md`), reference
  (`references/sweep-patterns.md`), and CLI scanner (`scripts/sweep.py`) to
  sweep the entire workspace and eradicate defect classes across code, tests,
  docs, and configuration.
- Added project owner authority rules and assistant meta-instruction bans
  across `human-writing` and `production-ready`, eliminating assistant coaching
  leaks, placeholder advice, and unselected license prompts.
- Added assistant coaching and meta-instruction detection patterns to
  `human-writing/scripts/scan.py` and `scripts/audit.py`.
- Added technical social media post writing reference
  (`human-writing/references/social-posts.md`) covering post themes, archetypes,
  platform rules for X and Reddit, hook engineering, and editing checklists.
- Added soft pattern detection in `human-writing/scripts/scan.py` for social media
  engagement bait and thread cliches.
- Added corporate release documentation suite and audit checks to
  `production-ready`, covering terms of service, privacy policy, third-party
  credits, security policy, contributing guidelines, and code of conduct.
- Added support for `--force-release`, `--personal`, `--skip-legal`, and
  `--skip-files` flags in `audit.py`.
- Added skill folder update checks to every skill so agents inspect git status in
  the skill directory before running.
- Added `scripts/check_skill_update.py` to inspect git status and branch tracking
  across known skill locations.
- Added `persistent-goal-execution` for preserving complete objectives,
  acceptance criteria, plans, authoritative evidence, and completion state
  across long coding tasks.
- Added `credential-safety` for checking credentials before commits, pushes,
  and production releases.
- Added `deep-research` for understanding source and target repositories before
  copying or porting a feature.
- Added `scripts/sync_skills.py`, a smart sync engine that fetches GitHub and
  GitLab, checks CI evidence for the `dev` branch, and updates each skills clone
  from the newest verified source. When GitHub Actions is unavailable and the
  GitLab `dev` pipeline passed, it switches a clean `main` clone to the tested
  `dev` branch.
- Added fish functions (`skill`, `pull_agent_skills`, `clone_agent_skills`,
  `update_agent_skill_repo`) plus bash and zsh functions and aliases in `shell/`,
  so the sync helpers can be installed from this repository.
- Added `shell/install.sh` to install the sync script and shell helpers into
  `${XDG_DATA_HOME:-$HOME/.local/share}/agent-skills/`, copy fish functions to
  `~/.config/fish/functions/`, and update `~/.bashrc` and `~/.zshrc`.
- Added `.gitlab-ci.yml` so GitLab validates the skills, scripts, and shell
  helpers on `dev` and `main`.

### Changed

- Made GitHub Actions in `bitzzzdev/skills` the authoritative CI source for this shared skills repository. GitLab remains a synchronization mirror and is not used as CI validation evidence.
- Added missing skill-folder update checks and repaired the invalid `base-package-tracker` skill metadata and content so GitHub validation can pass.

- Changed `install.sh` to back up existing skill paths and replace them with symlinks. Added coverage for directory and stale-symlink replacement, backup preservation, dry-run safety, and repeat installation.

- Added a mandatory post-push CI/CD watch loop to `context-rich-commits` and `production-ready`. Agents must monitor required checks for the exact pushed SHA, diagnose failures, push root-cause fixes, and rewatch each new commit until checks pass or an external blocker is documented.


- Integrated the six Ponytail skills into `production-ready` skill routing, with explicit triggers and boundaries for implementation, diff review, repository audits, shortcut debt, benchmark data, and help.

- Integrated `agent-self-awareness` into `production-ready` orchestration, the
  pre-audit workflow, the refresh pass, the skill selection matrix, and the
  audit recommendations. Non-frontier and unknown models must research before
  implementing, and the report records the execution mode.
- Integrated `context-search` into `production-ready` orchestration, the
  workflow as a pre-audit recovery step, the refresh pass, and the skill
  selection matrix. Prior transcripts are treated as leads that must be
  verified against git and the live worktree.
- Updated `audit.py` to recommend `context-search` when the skill is installed.
- Integrated `systematic-issue-sweep` into `production-ready` multi-skill
  orchestration and refresh pass, requiring workspace sweeps for any reported
  bug, typo, or user inconvenience before release.
- Integrated `systematic-issue-sweep` into `debug-and-fix` workflow to search
  and fix recurrences across all files after root cause resolution.
- Updated `audit.py` to recommend `systematic-issue-sweep` in production audits.
- Updated `human-writing` `SKILL.md` and `references/ai-tells.md` to require
  writing from the owner's perspective, ban assistant-to-developer coaching,
  and provide before/after examples for license sections and code comments.
- Updated `production-ready` `SKILL.md`, `references/docs.md`, and
  `references/legal-and-rules.md` to mandate owner perspective for license
  notices and READMEs, forbidding unselected option prompts.
- Updated `audit.py` to flag assistant meta-instructions in README and candidate
  release documents as stale.
- Updated `human-writing` `SKILL.md` with guidelines for technical social posts
  on X, Reddit, and developer forums, including the inverted rule of excitement,
  zero throat-clearing, platform rules, and before/after comparisons.
- Updated `production-ready` `SKILL.md` and `references/legal-and-rules.md` with
  enterprise document outlines, codebase audit steps, and architecture decision
  trees.
- Enhanced `audit.py` with clear output categorization across REQUIRED,
  RECOMMENDED, OPTIONAL, and USER-EXCLUDED document tiers.
- Added automatic private project detection and explicit user override handling
  in production readiness checks.
- Updated `validate_skills.py` to verify skill folder update checks in all skills.
- Updated `audit.py` and `production-ready` flow to inspect skill folder status
  and include `~/.copilot/skills`.
- Documented GitHub Copilot skill installation and update checks in README.
- Updated `production-ready` and the skills catalog to include the new goal
  execution skill.
- Added branch-aware push guidance: use `dev` first when available and require
  explicit confirmation before pushing to production.
- Clarified that all production work must be pushed to `dev` without
  confirmation first, while production pushes still require human approval.
- Added credential checks to the `production-ready` orchestration flow.
- Added deep research checks to the `production-ready` orchestration flow for
  copied or ported functionality.
- Updated release promotion to require a passing CI/CD check on the exact
  `dev` commit before automatically pushing it to production.



## Unreleased: mandatory stack research and CI

- Made stack-rules, error-docs-lookup, ci-watch, and cli-cicd-test mandatory
  for substantive software work. Agents research current stack versions,
  deprecations, alternatives, syntax, formats, and upstream changes before
  edits; read actual official online documentation for errors; and run all
  builds and tests through GitHub Actions on dev, never locally.
- Updated CI, debugging, testing, skill creation, Android, Fabric, and release
  guidance to remove conflicting local build and test instructions.

- Updated GitHub Actions to checkout v7.0.1 and setup-python v7.1.0, test Python 3.12 and 3.15, pin PyYAML 6.0.4, and run the full validator, scanner, Python, shell, installer, and sync checks. Disabled GitLab CI because GitLab is a content mirror only.

- Fixed the Git sync regression fixture to initialize bare remotes with an explicit `main` HEAD, avoiding Git's current default `master` reference after renaming the worktree branch.

- Fixed smart skill synchronization to prefer descendant commits over timestamp ordering when comparing GitHub and GitLab remote tips. The sync regression fixture now forces equal commit timestamps to guard against this case.

- Updated the always-on stack-rules and agent-self-awareness skills to prohibit local build/test reproduction and require GitHub Actions on dev.
