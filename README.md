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

The installer copies every top-level directory containing a `SKILL.md` into
the supported agent skill directories. On each run, it removes the existing
installed copy of each repository skill and copies the current version again.
This refreshes installed skills after a `git pull`. Unrelated skills are left
untouched. Local edits inside managed skill folders are overwritten. Use
`./install.sh --dry-run` to preview the replacements and copies.

| Agents | User skill directory |
|---|---|
| OpenCode, Codex, Cursor, Gemini CLI, GitHub Copilot CLI | ~/.agents/skills/ |
| Claude Code | ~/.claude/skills/ |
| Kiro | ~/.kiro/skills/ |


## Install project instructions

Run this from the skills repository to add shared agent instructions to another project:

    ./install.sh --workspace /path/to/project

Omit the path to use the current working directory:

    ./install.sh --workspace

This installs AGENTS.md for Codex and OpenCode, CLAUDE.md for Claude Code, GEMINI.md for Gemini CLI, .github/copilot-instructions.md for GitHub Copilot, .cursor/rules/shared-skills.mdc for Cursor, and .kiro/steering/shared-skills.md for Kiro.

Missing files are created. Existing files are preserved and receive the shared section. Later runs replace only the section between the shared-skills markers, leaving project-specific text outside it untouched. Destination symlinks are rejected. Preview with:

    ./install.sh --workspace /path/to/project --dry-run

Install or refresh both user-level skills and workspace instructions:

    ./install.sh --all /path/to/project

The workspace files tell agents to load shared skills and read selected skills in full. They cannot guarantee compliance if an agent ignores project instructions. Check the active agent's loaded-instructions view or context to confirm discovery.

## Repository workflow

- Work on dev or a feature branch.
- Read the current checkpoint and Git history before editing.
- Use skill-router for USE/SKIP selection. Do not use production-ready as a universal router.
- For defects, research issue trackers and maintainer fixes before implementing a behavior-preserving repair.
- Keep the complete feature and its registration points. Never delete a failing component merely to make a build pass.
- Push changes to dev and monitor GitHub Actions for the exact pushed SHA. Do not run project checks locally.
- Walk deploy-checklist, then promote to the production branch only after required CI passes and the user has explicitly authorized that target.

## Validation

The GitHub Actions workflow runs skill validation, Python compilation, writing scanner tests, changed-file checks, shell syntax checks, installer tests, and sync tests on Python 3.12 and 3.15. It uses the current checkout and setup-python actions with a pinned PyYAML dependency.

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
