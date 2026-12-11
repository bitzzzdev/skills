---
name: skill-router
description: Selects and loads the right skills for a task automatically. Run it by default at the start of every non-trivial task, whenever the user tags or mentions skill-router, and whenever scope, framework, files, or failure type changes. It inventories every available skill, marks the relevant ones USE, and loads them without the user naming any skill. This is the universal skill selector, not production-ready.
---

## Check for skill folder updates

Before applying this skill, check whether the skill folder has updates:

1. Identify the directory where this skill is installed, such as the active repository or the agent's user-level skills directory.
2. If the folder is inside a Git repository, run `git status --short --branch` from that directory, or run `git -C <skill-folder> status --short --branch` from elsewhere:
   ```bash
   git -C <skill-folder> status --short --branch
   ```
3. When network access is available, check for upstream changes:
   ```bash
   git -C <skill-folder> fetch --dry-run
   ```
4. If updates are available, pull them before proceeding. If the folder is not inside a Git repository, use the current installed files and report that no upstream check was available.

# Skill Router

Route every substantive task through the skills that actually apply. Do not wait for the user to name a skill. Do not assume a skill is irrelevant because it is absent from a remembered list.

## When to run

Run this skill at the start of every substantive task, whenever scope or technology changes, when a new failure or security concern appears, and after a model or harness switch.

When the user tags or mentions skill-router with no task text, take the task from the current conversation, attached files, and repository state, then route it. Ask one short question only when no task can be inferred.

Fast path: for a trivial request such as a one-line factual question or a small wording change, skip the inventory and apply only the baseline skills that obviously apply. Run the full routing as soon as the work grows past that.

## Inventory

1. Identify the active agent harness and its skill discovery mechanism.
2. Inspect the shared skills repository and installed skill directories when accessible.
3. Read the name and full frontmatter description of every available skill.
   Treat a personal skill as available only if installed in the active
   harness. Its presence in the shared source checkout does not activate it.
4. Include skills supplied by the active harness, project, and user.
5. Read the complete SKILL.md for every skill tagged USE, plus all references and scripts those skills require. Do not load every skill body by default.

New top-level skills become candidates automatically. Do not rely on a fixed allowlist.

| Skill | Default | When it applies |
|---|---|---|
| agent-self-awareness | USE | Every substantive task. Identify the active model and harness. |
| skill-router | USE | Every substantive task and material scope change. |
| human-writing | USE | Every task and all project-facing text and communication. No assistant voice, no coaching, no checklist prose. Applies to commits, docs, comments, logs, and progress files. |
| documentation | USE | Every substantive task. Keep the README, docs, changelog, and handoff accurate for what changed, and write any new technical document with it. |
| code-review | USE | Every task that changes code or configuration. Review your own diff with it before reporting completion, and review any diff or pull request you are given. |
| skill-recall | USE | Every substantive task. Save this routing decision to the state file and re-read it at checkpoints so skills stay in force mid session. |
| ci-watch | USE | Every development-branch push. Watch GitHub Actions for the exact SHA. |
| cli-cicd-test | USE | Every new or modified software project, including apps, websites, services, APIs, libraries, packages, desktop and mobile software, and CLI tools. Ensure CI exists and map every public behavior to automated functional coverage through CLI or headless harnesses. |
| context-rich-commits | USE | Start of work in an existing Git repository, and whenever committing, pushing, checkpointing, or handing off. |
| workspace-rules | USE | Every substantive task. Read and apply workspace-specific rules from RULES.md before making changes. |
| stack-rules | USE | Research and track workspace stack: current dependency versions, deprecated deps and replacements, new syntax/format, upstream changes. Run before writing or editing any code. |
| andrej-karpathy-guidelines | USE | Applies Andrej Karpathy's coding principles with behavior-preservation and root-cause fix rules. Use on every coding task. |
| debug-and-fix | USE | Debug any error or unexpected behavior, diagnose root cause, and fix it. Use for error messages, stack traces, "broke after the deploy", or when the cause is unclear. Always pair build failures with error-docs-lookup. |
| systematic-issue-sweep | USE | Sweep the entire workspace to find, fix, and prevent recurrences of any reported issue, bug, typo, style flaw, or logic error. |
| tech-debt | USE | Identifies, categorizes, and prioritizes technical debt. Use for code health reviews, refactoring priorities, and maintenance backlogs. |
| testing-strategy | USE | Writing or changing tests, planning coverage, and every defect fix that needs a regression test. |
| ponytail | USE | Keeps implementation simple without dropping required behavior, root-cause fixes, integration points, or verification. |
| ponytail-audit | USE | Audits the whole repository for bugs, security, scaling, tests, performance, and verified dead code. |
| ponytail-debt | USE | Tracks deliberate shortcuts (shortcut: comments) as a debt ledger. |
| ponytail-gain | USE | Displays published Ponytail benchmark results without inventing project savings. |
| ponytail-help | USE | Quick reference for Ponytail levels and companion skills. |
| error-docs-lookup | USE | Every build, compile, syntax, type, lint, install, test, runtime, and CI failure. Always search the web for the exact versioned error and open official documentation before editing. |
| issue-research | USE | Research bug reports and unexpected behavior against upstream GitHub/GitLab issues, PRs, discussions, release notes, and maintainer fixes before implementing any change. |
| context-search | Conditional | New sessions, resumed work, or possible prior agent work. |
| credential-safety | Conditional | Before commits, pushes, releases, or credential changes. |
| architecture | Conditional | Choosing between technologies, or recording a design decision as an ADR. |
| deploy-checklist | Conditional | Before any deploy, release, or promotion from dev to a production branch. |
| incident-response | Conditional | Production outage, urgent alerts, status updates during an incident, and postmortems. |
| skill-creator | Conditional | Creating, editing, testing, or packaging a skill, and improving a skill description. |
| production-ready | Conditional | Only when the user asks for release readiness or a release audit. |
| android-app-dev | Conditional | Native Android development with Kotlin/Java, Compose, Gradle, and CI guidance. |
| base-package-tracker | Conditional | Tracks upstream package releases and downstream integration impact. |
| bento-terminal-orchestration | Conditional | Coordinates interactive agents in SSH terminals using tmux, Zellij, or Screen. |
| deep-research | Conditional | Reconstructs feature behavior and integration context from a user-provided repository before porting or adapting. |
| google-seo-skill | Conditional | Applies Google's official SEO guidance to public websites intended to rank in search. |
| iris-shaderpack-dev | Conditional | Develop and debug Iris and OptiFine-compatible Minecraft shaderpacks. |
| minecraft-fabric-mod | Conditional | Develop Minecraft Java mods using Fabric and Loom. |
| modrinth-rules | Conditional | Check a Minecraft mod project against Modrinth's Content Rules and Terms of Use before publishing. |
| parallel-agent-orchestration | Conditional | Coordinates multiple interactive coding agents in one SSH terminal using tmux, Zellij, or Screen. |
| persistent-goal-execution | Conditional | Keeps an agent focused on the complete user objective across long coding tasks, retries, waits, and context changes. |
| system-design | Conditional | Designs systems, services, and APIs. Use before building a new component, not for fixing bugs. |
| threejs-awwwards-site | Conditional | Builds Three.js and WebGL award-style sites with scroll choreography and performance fallbacks. |
| website-layout-replicator | Conditional | Recreates a reference website layout using the project's own content and assets. |
| architecture | Conditional | Choosing between technologies, or recording a design decision as an ADR. |
| deploy-checklist | Conditional | Before any deploy, release, or promotion from dev to a production branch. |
| incident-response | Conditional | Production outage, urgent alerts, status updates during an incident, and postmortems. |
| standup | Conditional | Daily standup or progress summaries built from recent activity. |
| skill-creator | Conditional | Creating, editing, testing, or packaging a skill, and improving a skill description. |
| production-ready | Conditional | Only when the user asks for release readiness or a release audit. |
| android-app-dev | Conditional | Native Android development with Kotlin/Java, Compose, Gradle, and CI guidance. |
| base-package-tracker | Conditional | Tracks upstream package releases and downstream integration impact. |
| bento-terminal-orchestration | Conditional | Coordinates interactive agents in SSH terminals using tmux, Zellij, or Screen. |
| deep-research | Conditional | Reconstructs feature behavior and integration context from a user-provided repository before porting or adapting. |
| google-seo-skill | Conditional | Applies Google's official SEO guidance to public websites intended to rank in search. |
| iris-shaderpack-dev | Conditional | Develop and debug Iris and OptiFine-compatible Minecraft shaderpacks. |
| minecraft-fabric-mod | Conditional | Develop Minecraft Java mods using Fabric and Loom. |
| modrinth-rules | Conditional | Check a Minecraft mod project against Modrinth's Content Rules and Terms of Use before publishing. |
| parallel-agent-orchestration | Conditional | Coordinates multiple interactive coding agents in one SSH terminal using tmux, Zellij, or Screen. |
| persistent-goal-execution | Conditional | Keeps an agent focused on the complete user objective across long coding tasks, retries, waits, and context changes. |
| system-design | Conditional | Designs systems, services, and APIs. Use before building a new component, not for fixing bugs. |
| threejs-awwwards-site | Conditional | Builds Three.js and WebGL award-style sites with scroll choreography and performance fallbacks. |
| website-layout-replicator | Conditional | Recreates a reference website layout using the project's own content and assets. |

Do not disable model reasoning or alter agent settings as a token-saving measure. Change model, thinking, reasoning, or provider settings only when the user explicitly requests that separate task.

## Tag every skill

Decide USE or SKIP for every skill, then show a concise table of the USE skills in the task plan or response, followed by one line counting the skipped skills. Show the full USE and SKIP table only when the user asks for it or a SKIP decision is not obvious. The table format is:

| Skill | Tag | Reason |
|---|---|---|
| skill name | USE or SKIP | One concrete reason tied to the task |

- Decide a tag for every skill in the inventory, not only skills named here. Display only the USE rows by default.
- Use USE when the task matches the skill's trigger or a required workflow depends on it.
- Use SKIP when the skill does not match the project, task, files, or current stage.
- If uncertain, inspect the skill before deciding.
- If a needed skill is unavailable, tag it BLOCKED or SKIP with the reason. Never claim to have used a missing skill.
- Re-run the matrix when new work changes which skills apply.
- Keep the matrix short.

## Routing hints

- Remote repository, CI, deployment, and cloud work: use the cloud and CI section of the active
  workspace instructions for authentication and target discovery. Select CI and provider
  skills from their installed descriptions. Include the relevant Watson,
  Vercel, GitHub, GitLab, or other provider skill when available and configured.
- Repository and remote work: use `bitzzdev` when installed. Load its account
  and mirror rules before choosing the account, remote, or push target.
- CI scope: use `ci-cd-build-only` for a build or artifact check, or
  `ci-cd-maximum-testing` for comprehensive validation. Use `ci-watch` for
  exact-SHA follow-through. The project's required jobs govern either path.

Use these signals to shortlist skills quickly, then confirm against the inventory. They are hints, not an allowlist. A skill that is not listed here still becomes a candidate when its description matches the task.

- Writing of any kind: human-writing always. It applies to every task's communication and artifacts, including commits, docs, comments, logs, and UI copy. No assistant voice, no coaching, no checklist prose.
- Code quality and production: code-review, testing-strategy, systematic-issue-sweep, ponytail-audit, deploy-checklist, error-docs-lookup, issue-research, debug-and-fix. Apply these before any push to make sure the change is correct, tested, and safe.
- Bug, regression, crash, or wrong behavior: issue-research, debug-and-fix, then systematic-issue-sweep after the fix.
- Every failed build, compile, syntax, type, lint, install, test, runtime, or
  CI command: error-docs-lookup and a web search for the exact versioned error
  before editing, plus debug-and-fix and issue-research where applicable.
- Minecraft, Fabric, mixin, or Java mod work: minecraft-fabric-mod, plus the defect skills above when something fails.
- Shader packs: iris-shaderpack-dev. Android apps: android-app-dev. Three.js or award-style sites: threejs-awwwards-site. Copying a site layout: website-layout-replicator. Search ranking work: google-seo-skill.
- Wide research or comparison of sources: deep-research. Independent subtasks that can run at once: parallel-agent-orchestration. Several interactive agents on one server: bento-terminal-orchestration. Long goals that must survive interruptions: persistent-goal-execution.
- Always on, even when not named: documentation, code-review, skill-recall, workspace-rules, stack-rules, error-docs-lookup, issue-research, debug-and-fix, systematic-issue-sweep, tech-debt, testing-strategy, ci-watch, cli-cicd-test, ponytail, ponytail-audit, ponytail-debt, ponytail-gain, ponytail-help. Reviewing a diff or pull request: code-review, plus credential-safety before merging. Structured bug sessions: debug-and-fix together with error-docs-lookup.
- Long sessions, resumed or compacted work, or many agents: skill-recall.
- Writing READMEs, API docs, runbooks, or guides: documentation with human-writing. Designing a new system, API, or data model: system-design, then architecture to record the decision as an ADR.
- Writing or changing tests, or fixing a defect: testing-strategy for the plan and the regression test, with debug-and-fix for the fix.
- Refactoring priorities, code health, or a maintenance backlog: tech-debt, with ponytail-debt for recorded shortcuts and ponytail-audit for a repository audit.
- Production outage, urgent alert, or postmortem: incident-response, with debug-and-fix for the root cause. Stand-up or progress summary: standup.
- Creating, changing, testing, or packaging a skill, or tuning a skill description: skill-creator, then update skill-router, skill-recall, the README catalog, and the changelog when behavior changes.
- Dependency or package release impact: base-package-tracker.
- Commit, push, checkpoint, CI watch, or handoff: context-rich-commits, plus credential-safety before pushing, and deploy-checklist before promoting to a production branch. Push to the configured development branch first. Run required validation in the project CI and monitor the exact SHA with ci-watch.
- Use ci-watch after each development push. Follow the configured provider for the project. For this skills repository, use the GitHub connector or `gh` to monitor GitHub Actions.
- Checking a Minecraft mod project against Modrinth's Content Rules and Terms of
  Use before publishing: modrinth-rules.
- Every new or modified software project, including apps, websites, services,
  APIs, libraries, packages, desktop and mobile software, and CLI tools:
  cli-cicd-test and testing-strategy. Ensure CI exists and map public behavior
  to automated CLI or headless functional tests.
- Release readiness or a release audit, only when the user asks: production-ready.

## Skill dependencies

Some skills depend on other skills and route to them first. When a skill is tagged USE, also load its dependencies unless the context makes them irrelevant:

- **issue-research → debug-and-fix**: Debug any error or unexpected behavior first researches the issue in upstream trackers before fixing. Tagging `debug` or `fix` routes to `issue-research`, then `debug-and-fix`.
- **debug-and-fix → error-docs-lookup**: Every build, compile, lint, install, test, or CI failure reads current official docs before editing.
- **debug-and-fix → systematic-issue-sweep**: After fixing a defect, sweep the workspace for the same pattern so it cannot recur.
- **ci-watch → cli-cicd-test**: Every software change and CI failure uses the project CI for build and behavior verification. Monitor the exact SHA with the configured provider. Never run checks locally.
- **ci-cicd-test → testing-strategy**: Testing functions and combinations uses the project's test strategy and coverage plan.
- **ci-cicd-test → debug-and-fix**: If CI/CD tests fail, diagnose and fix the root cause.
- **code-review → testing-strategy**: Reviewing tests checks coverage and regression guards.
- **code-review → credential-safety**: Reviewing commits and pushes checks for secrets before remote writes.
- **deploy-checklist → ci-watch**: Before promoting to production, CI must pass for the exact commit.
- **deploy-checklist → credential-safety**: Pre-deployment checks include credential safety before pushes.
- **production-ready → deploy-checklist**: Release readiness walks the deployment checklist before any production branch promotion.
- **production-ready → context-rich-commits**: Release commits carry full context, verification, and CI monitoring.
- **systematic-issue-sweep → debug-and-fix**: Sweeping finds defect patterns; fixing them uses debug-and-fix root-cause repair.
- **testing-strategy → debug-and-fix**: Every defect fix needs a regression test that fails before the fix and passes after it.

## Load and combine

1. Read every USE skill's complete SKILL.md.
2. Read references, templates, scripts, and examples explicitly required by those skills.
3. Apply compatible rules together. A domain skill does not replace debugging, research, security, or repository instructions.
4. Resolve conflicts in this order: user's current explicit requirements, repository instructions, specific domain requirements, then general skills. Record material conflicts.
5. Prefer the most specific skill for implementation details and the universal baseline for task discipline.

## Keep the decision alive

After tagging skills, hand the decision to skill-recall: write the state file, name the checkpoints, and start the optional timer or watcher when the harness supports it. Re-run the matrix and refresh the state file whenever scope changes. When delegating, include the always-on skills and the state file path in every worker contract.

## Protect the actual objective

- Do not shrink the user's requested outcome to make a task easier or a diff smaller.
- Do not use production-ready as the default orchestrator for ordinary coding, debugging, research, or writing.
- Do not remove a feature, registration, module, test, or integration merely to make an error disappear.
- Minimal implementation means the least complex implementation that fully preserves required behavior and passes verification.
- A deletion requires evidence that removal is requested or that code is genuinely obsolete, including dynamic and configuration-based references.
- For defects, route through issue-research and debug-and-fix. Use systematic-issue-sweep when the defect pattern may recur.

## Report

For substantive work, report the inventory source, the USE skills with one reason each, and the count of skipped skills. Keep it to a few lines.

## Mandatory shared skill synchronization

Before routing every substantive task, fetch the latest `dev` branch from
`https://github.com/bitzzzdev/skills.git`. GitHub is the source of truth.
Inspect its current commit and inventory, then fast-forward a clean dev
checkout. Never discard or overwrite uncommitted work. If the installed copy
is dirty or on another branch, read the latest dev files through the GitHub
connector or a separate clean checkout. GitLab
`https://gitlab.com/bitzzdev/skills.git` is a content mirror only and must
never override GitHub or serve as a fallback. Re-read changed applicable skills
and rerun the routing matrix.
New and updated shared rules apply immediately after synchronization.


## Mandatory project stack and CI policy

Load `stack-rules` before every code or dependency change. Load
`error-docs-lookup` whenever an error, syntax issue, build failure, or API
problem occurs, and read the actual official online documentation. Load
`ci-watch` after every dev push and `cli-cicd-test` for software changes.
All required validation for this skills repository runs in GitHub Actions on
GitHub `dev`. Other projects use the CI provider set in their project rules.
