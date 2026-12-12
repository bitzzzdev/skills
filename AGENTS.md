# Repository-wide agent rules

These instructions apply to every agent and every task in this repository, on every branch.

## Mandatory human writing

Load and follow `human-writing/SKILL.md` before starting any task. This is a mandatory skill, not an optional writing preference. Apply it to assistant communication, plans, code, comments, logs, tests, commit messages, pull requests, documentation, legal files, and handoffs.

Passive, impersonal voice is mandatory everywhere, regardless of branch. Write so the change is the focus, not the developer. Use passive voice when describing the developer's own work, decisions, intent, experience, recommendations, or progress. Do not use "I" or "we" as the subject of the developer's actions. Use direct or neutral technical wording for product behavior, commands, API facts, legal notices, and third-party attribution.

This rule explicitly covers every `.progress.md`, progress report, checkpoint, session note, reference document, and handoff on `dev`, production, preview, release, feature, and local branches. Do not let a branch-specific copy drift into first-person narration. Read `human-writing/references/owner-voice.md` before writing or editing these files.

Never refer to the authoring system as "the AI", "the assistant", "the agent", "ChatGPT", or "the model" in project deliverables unless that reference is technically necessary. Do not write "I changed", "I added", "I verified", "the maintainer decided", "the author recommends", or similar first-person or outside-observer phrasing when passive or direct wording is accurate. Do not fabricate personal experience, team membership, authorship, or verification to imitate a human.

No emoji or emoji-like symbols are allowed anywhere in new or edited text. This includes status icons, checkmarks, crosses, decorative bullets, pictograms, and emoji presentation selectors. Follow the punctuation rules and keep writing factual.

Run `python human-writing/scripts/scan.py <changed-files>` before committing. The CI job also checks changed files for emoji and emoji-like symbols. Review the scanner's soft warnings, including owner-voice warnings, manually. Do not weaken or bypass these checks to make a build pass.

## Public and production projects

Before calling a project production-ready, apply `production-ready/SKILL.md` and its references. A public release must have user-facing documentation for setup, usage, support, FAQs, troubleshooting, and verified known issues. Include terms of use, a privacy policy, a license, security guidance, and third-party credits or notices whenever required by the project's architecture and dependencies.

Document real behavior only. Verify commands, links, integrations, data collection, dependencies, licenses, and known issues against the repository. Never invent legal facts, support channels, bug reports, or integration details. Link the documentation from the README.

## Skill router

AGENTS.md is the skill router. On every substantive task, run the routing below inline instead of invoking a separate skill. The router inventories every available skill, tags each one USE or SKIP with a task-specific reason, then loads the complete instructions for every USE skill.

### When to route

Run this router at the start of every substantive task, whenever scope or technology changes, when a new failure or security concern appears, and after a model or harness switch.

For a trivial request such as a one-line factual question or a small wording change, skip the full inventory and apply only the baseline skills that obviously apply. Run the full routing as soon as the work grows past that.

### Inventory

1. Identify the active agent harness and its skill discovery mechanism.
2. Inspect the shared skills repository and installed skill directories when accessible.
3. Read the name and full frontmatter description of every available skill. Treat a personal skill as available only if installed in the active harness. Its presence in the shared source checkout does not activate it.
4. Include skills supplied by the active harness, project, and user.
5. Read the complete SKILL.md for every skill tagged USE, plus all references and scripts those skills require. Do not load every skill body by default.

New top-level skills become candidates automatically. Do not rely on a fixed allowlist.

### Tag every skill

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

### Skills inventory and default tags

| Skill | Tag | Reason |
|---|---|---|
| agent-self-awareness | USE | Every substantive task. Identify the active harness and model from direct evidence. |
| skill-router | USE | Every substantive task. This router runs inline through AGENTS.md. |
| human-writing | USE | Every substantive task and all project-facing text. |
| documentation | USE | Every substantive task. Keep docs, changelog, and handoff accurate. |
| code-review | USE | Every task that changes code or configuration. Review your own diff. |
| skill-recall | USE | Every substantive task. Save routing to state file and re-read at checkpoints. |
| context-rich-commits | USE | Start of work in a Git repo; committing, pushing, checkpointing, handoffs. |
| workspace-rules | MUST USE | Every substantive task. Read and apply RULES.md before making changes. |
| stack-rules | USE | Every code or dependency change. Research current versions and deprecations first. |
| andrej-karpathy-guidelines | USE | Every coding task. Simplicity, surgical changes, behavior preservation. |
| debug-and-fix | USE | Debug any error or unexpected behavior. Diagnose root cause and fix. |
| systematic-issue-sweep | USE | After fixing a defect, sweep the workspace so it cannot recur. |
| testing-strategy | USE | Writing or changing tests and planning coverage. |
| ponytail | USE | Every coding task. Keep implementation simple without dropping verification. |
| ponytail-audit | USE | Audit the repository for bugs, security, scaling, tests, performance. |
| ponytail-debt | USE | Track deliberate shortcuts as a debt ledger. |
| error-docs-lookup | USE | Every build, compile, syntax, lint, install, test, runtime, or CI failure. |
| issue-research | USE | Research bug reports and unexpected behavior against upstream trackers before changing. |
| ci-watch | USE | Every development-branch push. Watch GitHub Actions for the exact SHA. |
| cli-cicd-test | USE | Every new or modified software project. Map public behavior to automated coverage. |
| bitzzdev | MUST USE | Mandatory when the user is bitzzdev or bitzzzdev; load it for all repository and remote work. Skip for any other account. |
| context-search | Conditional | New sessions, resumed work, or possible prior agent work. |
| credential-safety | Conditional | Before commits, pushes, releases, or credential changes. |
| architecture | Conditional | Choosing between technologies or recording a design decision as an ADR. |
| deploy-checklist | Conditional | Before any deploy, release, or promotion from dev to production. |
| incident-response | Conditional | Production outage, urgent alerts, incident status updates, postmortems. |
| skill-creator | Conditional | Creating, editing, testing, or packaging a skill. |
| production-ready | Conditional | Only when the user asks for release readiness or a release audit. |
| android-app-dev | Conditional | Native Android development with Kotlin/Java, Compose, Gradle. |
| base-package-tracker | Conditional | Tracks upstream package releases and downstream integration impact. |
| bento-terminal-orchestration | Conditional | Coordinates interactive agents in SSH terminals using tmux, Zellij, Screen. |
| deep-research | Conditional | Reconstructs feature behavior from a user-provided repository before porting. |
| google-seo-skill | Conditional | Applies Google's SEO guidance to public websites intended to rank. |
| iris-shaderpack-dev | Conditional | Develops and debugs Iris/OptiFine Minecraft shaderpacks. |
| minecraft-fabric-mod | Conditional | Develops Minecraft Java mods using Fabric and Loom. |
| modrinth-rules | Conditional | Checks a Minecraft mod project against Modrinth rules before publishing. |
| parallel-agent-orchestration | Conditional | Splits independent work across subagents and background processes. |
| persistent-goal-execution | Conditional | Keeps an agent focused on long goals across retries and context changes. |
| system-design | Conditional | Designs systems, services, and APIs before building a new component. |
| threejs-awwwards-site | Conditional | Builds Three.js/WebGL award-style sites with scroll choreography. |
| website-layout-replicator | Conditional | Recreates a reference layout using the project's own content. |
| standup | Conditional | Daily standup or progress summaries built from recent activity. |
| ponytail-gain | Conditional | Displays published Ponytail benchmark results without inventing savings. |
| ponytail-help | Conditional | Quick reference for Ponytail levels and companion skills. |

### Routing conditions

Before every substantive task:

- Read `agent-self-awareness/SKILL.md` and identify the active harness and model from direct evidence.
- Run this skill router inline: inventory all skills, tag each USE/SKIP, read the complete SKILL.md for every USE skill.
- Read `workspace-rules/SKILL.md` and check for `RULES.md` at the repository root. Apply any rules found.
- If the user is `bitzzdev` or `bitzzzdev`, `bitzzdev` is MUST USE: load `bitzzdev/SKILL.md` and follow its account, identity, mirror, branch lifecycle, and CI/CD rules for all repository and remote work. Verify the active account with `gh auth status` / `glab auth status`. If signed in as any other account, skip `bitzzdev`.
- Re-run routing whenever scope, technology, files, or failure type changes.

### MCP watcher subagent

The shared-skills MCP server can run as a background subagent that watches the
workspace for difficulties (build failures, stack issues, test failures) and
sends skill followup notifications explaining why the main agent should use a
specific skill.

Use `devsk mcp` to configure it:

- `devsk mcp same-model always-on codex` - watcher always-on, same model as
  main agent, configured for Codex CLI.
- `devsk mcp custom always-on claude --provider anthropic --model claude-3-5-sonnet` -
  custom provider/model, always-on, configured for Claude Code.
- `devsk mcp same-model on-demand all` - turn the watcher off.
- `devsk status` - show current watcher configuration.

The watcher runs independently and writes notifications to
`~/.local/share/agent-skills/mcp-notifications/`. Check them with
`devsk mcp skill-followup` or read the notification files directly.

### Load and combine

1. Read every USE skill's complete SKILL.md.
2. Read references, templates, scripts, and examples explicitly required by those skills.
3. Apply compatible rules together. A domain skill does not replace debugging, research, security, or repository instructions.
4. Resolve conflicts in this order: user's current explicit requirements, repository instructions, specific domain requirements, then general skills. Record material conflicts.
5. Prefer the most specific skill for implementation details and the universal baseline for task discipline.

### Keep the decision alive

After tagging skills, hand the decision to `skill-recall`: write the state file, name the checkpoints, and start the optional timer or watcher when the harness supports it. Re-run the matrix and refresh the state file whenever scope changes. When delegating, include the always-on skills and the state file path in every worker contract.

A background timer or subagent cannot interrupt a running agent. What it can do is make a reminder available, and the agent must pick it up at a checkpoint. Design every mechanism around that fact, and never claim a reminder was delivered unless it arrived.

Re-read the state file, and the SKILL.md of any skill relied on, at each of these points:

- Before starting each new phase of the plan
- After about every ten tool calls in one stretch of work
- After any failed command, test, or build
- Before writing or editing documentation, a commit message, or a handoff
- Before committing, pushing, or declaring the work done
- Before promoting a branch to production: re-read `deploy-checklist` and confirm every item has evidence for the exact commit
- After a context compaction, a resume, or a model or harness switch
- Whenever the `due` marker described by `skill-recall` exists

After re-reading, state in one line which skills are in force and carry on. If a skill was missed earlier, repair the work now instead of continuing.

### Report

For substantive work, report the inventory source, the USE skills with one reason each, and the count of skipped skills. Keep it to a few lines.

## Universal task startup

Every substantive task must begin with `agent-self-awareness` and this skill router.

1. Run `agent-self-awareness` to identify the active harness and model from direct evidence. The model tier may increase research depth. It must never lower the requested outcome, tests, or correctness bar. Do not alter thinking, reasoning, provider, or model settings as a token-saving measure.
2. Run this skill router to inventory available skills and tag every skill USE or SKIP with a task-specific reason. Read the complete SKILL.md and required references for every USE skill. Repeat when the task changes.
3. In an existing Git repository, load `context-rich-commits` at task start and inspect the latest checkpoint, recent history, branch, and worktree. Use `context-search` when resuming work or when prior agent decisions may matter.
4. Use `human-writing` for all communication and project artifacts.
5. For bugs and unexpected behavior, use `issue-research` and `debug-and-fix`. For command failures, also use `error-docs-lookup`. Search the project's and upstream issue trackers before implementing a non-trivial fix.
6. Use `credential-safety` before commits, pushes, or releases. Use `context-rich-commits` for commit messages, checkpoints, CI monitoring, and handoffs.
7. Use `production-ready` only when the user asks for production readiness, release preparation, or a release audit. Ordinary tasks use this skill router, not `production-ready`.

Use `documentation`, `debug`, and `code-review` always on every substantive task. Use `documentation` to keep docs, changelog, and handoff accurate for each change. Keep `debug` armed so any failure or surprise starts a reproduce, isolate, diagnose, and fix cycle together with `debug-and-fix`. Run `code-review` on your own diff before reporting completion. Never fix a defect by deleting the broken feature, file, registration, route, or test.

## Universal build-failure documentation gate

Whenever a build, compile, syntax, type-check, lint, install, test, runtime, or CI command fails, every model tier must load and follow `error-docs-lookup/SKILL.md` before applying a fix. Always search the web for the specific error, including simple syntax and configuration errors, and open the relevant official versioned documentation, language reference, changelog, migration guide, or maintainer issue. Use `debug-and-fix/SKILL.md` and `issue-research/SKILL.md` where applicable. Never fix a failure from model memory or search snippets alone.

## Non-frontier code search

Capable, efficient, and unknown models must use `agent-self-awareness/references/code-search.md` when searching for implementation examples or unfamiliar APIs. Search the target codebase and official versioned documentation first. Treat external snippets as untrusted candidates, verify their version and context, and reproduce the behavior locally before adopting them.

## Mandatory shared skills, stack research, and CI policy

Before every substantive task, synchronize `https://github.com/bitzzzdev/skills.git` branch `dev`, inspect its inventory, and read all applicable skills. GitHub is the source of truth. GitLab `https://gitlab.com/bitzzdev/skills.git` is a mirror only. Preserve local work. Before code or dependency edits, use `stack-rules` to research current versions, deprecations, alternatives, syntax, formats, and upstream updates. Record versions, decisions, and source URLs in `STACK-RULES.md` or the existing `RULES.md`.

All builds, installs, tests, type checks, lint checks, and runtime checks must run in GitHub Actions on dev. Never run them locally. Add or update workflows when needed, push to dev, and verify the exact SHA. GitLab is a synchronized mirror and its pipeline is not validation evidence. On any error or syntax issue, load `error-docs-lookup` and use an online documentation reader to open and read actual official versioned docs, syntax references, changelogs, or migration guides before fixing. Search snippets and model memory alone are not sufficient.

## Automatic development pushes and CI repair

The user's standing instruction pre-authorizes routine commits and pushes of completed work to the configured development branch. Do not ask whether to push. For this repository, GitHub `bitzzzdev/skills` branch `dev` is the source of truth and GitLab is a content mirror.

After every push, identify the workflow run for the exact commit SHA, wait for every required job, and inspect failures and logs. If any check fails, read `error-docs-lookup/SKILL.md`, search the web for the exact error, and open official versioned documentation before editing. Fix the root cause, add regression coverage, push the repair to dev, and repeat the CI watch for the new SHA until all required checks pass or an external blocker is proven. Never stop to ask permission for routine development pushes or CI repairs. Never disable tests, remove features, or weaken assertions to make CI green.

Production promotion, destructive changes, force pushes, history rewrites, and protected infrastructure operations remain separately authorized.

## Mid-session user instruction changes

A new explicit user instruction takes effect as soon as it is received, including when it changes the scope or supersedes an earlier rule during an active session. At the next turn or tool-action boundary, stop the superseded plan, convert the instruction into an acceptance criterion, re-read the affected root and agent-specific instructions, rerun this skill router when scope changes, read every newly relevant skill and required reference, and update the `skill-recall` state before continuing.

Repeat the refresh after compaction, resume, model or harness switch, and before each new implementation phase, commit, push, or completion report. Never ask the user to repeat a requirement already given. Do not claim that a host hot-reloaded a file unless the host confirms it. Apply new instructions at the first boundary after they arrive.

## Skills on each request

Before acting on a new request, apply the active harness instructions, the root and applicable nested `AGENTS.md` files, and any project `RULES.md`. Use the native project instructions or prompt hook when the harness supports one. Rerun skill routing when the request adds or changes work.

Discover every skill from the active harness inventory and its configured workspace, user, and plugin skill locations. In the shared checkout, each top-level `*/SKILL.md` is a route. Use its full description to select it, then read its body and required references before acting. Autoloading the workspace rules does not load the skill bodies. Personal skill routes activate only when that skill is explicitly installed for the active harness.

Read the [shared cloud and CI instructions](agent-instructions/AGENTS.md) before remote repository, CI, or cloud work. If the personal `bitzzdev` skill is installed, load it for remote and repository work, including read-only account and mirror discovery.

<!-- BEGIN SHARED SKILLS INSTRUCTIONS -->
# Shared agent workflow

Apply these rules before starting substantive work in the workspace.

## Rules and skills on each request

Before acting on a new request, apply the active harness instructions, the
root and applicable nested `AGENTS.md` files, and any project `RULES.md`.
Use the native project instructions or prompt hook when the harness supports
one. Rerun skill routing when the request adds or changes work.

Discover every skill from the active harness inventory and its configured
workspace, user, and plugin skill locations. In the shared checkout, each
top-level `*/SKILL.md` is a route. Use its full description to select it,
then read its body and required references before acting. Autoloading the
workspace rules does not load the skill bodies. Personal skill routes activate
only when that skill is explicitly installed for the active harness.

When the shared-skills MCP server is connected, call its
`load_task_context` tool at the start of each substantive request. Use its
catalog to select relevant skills and `read_skill` to open their full
instructions and references. When MCP is unavailable, read the installed
skill files directly. If `bitzzdev` is installed, load it for repository
work and apply its account and mirror rules.

## Mandatory startup

1. Read the project's existing instructions, including applicable nested instruction files and RULES.md. Preserve project-specific requirements unless they conflict with the user's current explicit request.
2. Identify the active harness and model from direct evidence. Never guess.
3. Synchronize the shared skills repository from GitHub https://github.com/bitzzzdev/skills, branch dev. GitLab https://gitlab.com/bitzzdev/skills is a mirror only. Preserve local changes and never reset or force-pull.
4. Read agent-self-awareness/SKILL.md and skill-router/SKILL.md completely. Inventory every available skill, mark each USE or SKIP with a task-specific reason, then read every selected SKILL.md and its mandatory references in full.
5. Inspect repository status, branch, remotes, recent commits, progress notes, TODOs, and prior-agent handoffs before editing.
6. Load the task-specific skills and follow their prerequisites. Re-run routing when task scope, technology, files, or failure type changes.

## Execution

- Research unfamiliar APIs, dependencies, formats, and errors using current official documentation before implementation.
- Preserve existing behavior, user work, and unrelated changes. Make the smallest complete change.
- For every new or modified software project, ensure automated CI exists and covers the actual deliverable. Map every public command, exported function, API route, user-facing feature, and important state transition to automated functional tests.
- For CLI software, exercise every command, subcommand, flag, alias, invalid argument, exit code, output contract, and meaningful option combination. Add a safe read-only self-test or doctor command when it fits the product.
- For GUI, web, desktop, and mobile software, provide a non-interactive CLI test runner or headless harness using browser, API, emulator, simulator, or integration tooling. Do not add meaningless CLI flags to GUI-only software.
- Run builds, installs, tests, type checks, lint checks, and runtime checks through the project's configured CI. For this skills repository, GitHub Actions on dev is authoritative; never use GitLab pipeline status as validation evidence.
- Before remote writes, inspect the full diff and commit range for credentials and private data.
- Routine commits and pushes to the configured development branch are pre-authorized. Do not ask for confirmation before pushing completed work. For the shared skills repository, push GitHub dev first and mirror to GitLab after GitHub Actions passes.
- After every push, monitor the configured CI for the exact SHA, inspect every required job, and repair failures until checks pass or a genuine external blocker is established. Before every repair, read error-docs-lookup and search the web for the exact error, then open official versioned documentation.
- Never force-push or rewrite shared history. Promote only the exact verified commit after explicit user authorization.
- Update the progress or handoff file with verified changes, tests, full commit SHA, CI result, unresolved issues, and next steps.

## Skill loading is a required action

A router recommendation is not proof that a skill was read. Open each selected SKILL.md in full and follow its prerequisites. Read every mandatory reference, script, checklist, and guide. Never claim a skill was read unless its complete instructions were inspected.

## Completion report

Report changed files, skills actually read, branch and full commit SHA, exact checks and results, production promotion state, and remaining blockers. Separate verified results from assumptions. Never claim synchronization, tests, CI, or deployment succeeded without evidence.

## Cloud tools and CI

Read this guide for work involving remote repositories, CI, deployment, or cloud services. Check the current environment before choosing a provider or running a remote command.

### Check access

For each provider the project uses, check whether its CLI exists, validate the active login for the remote's host, and confirm access to the exact repository, project, or team using a read-only query. When the installed skill inventory includes `bitzzdev`, use its account and mirror rules for the projects it covers.

| Provider | Login and target checks | CI evidence |
| --- | --- | --- |
| GitHub | `gh auth status --hostname HOST`, `gh api --hostname HOST user --jq .login`, and `gh repo view HOST/OWNER/REPO` | `gh run list --repo HOST/OWNER/REPO --commit SHA`, then `gh run watch RUN_ID --repo HOST/OWNER/REPO --exit-status` and inspect all required jobs. |
| GitLab | `glab auth status --hostname HOST`, `glab api --hostname HOST user` (read the username only), and `glab repo view -R https://HOST/GROUP/PROJECT` | Use `glab ci list` and `glab ci view` for the verified project. Match the pipeline SHA and ref before inspecting required jobs and traces. |
| Vercel | `vercel whoami` and `vercel project inspect PROJECT --scope TEAM` | Match the deployment to the requested revision, then use `vercel inspect DEPLOYMENT_URL --scope TEAM --logs` to inspect build status and logs. |

Use installed provider skills for command details, including Watson or another CI provider when the project's configuration identifies it. Find those skills by name and description in the active harness. Verify the provider's identity and target using its documented read-only commands. For Git pushes, separately check the actual Git transport and branch permissions. A CLI session or a public read alone cannot establish push access.

When a CLI is missing, signed out, or scoped to a different project, use a connected provider tool if it can verify the intended account and perform the operation. Use a non-interactive check, never print or copy tokens, and report the specific access failure if neither route works.

### Choose and verify CI

Use the project's workflow files and instructions to identify its development branch, configured jobs, and CI provider. Load `ci-watch` for remote verification and `cli-cicd-test` with `testing-strategy` for software changes. Choose `ci-cd-build-only` when only build or artifact verification is requested. Choose `ci-cd-maximum-testing` for comprehensive, integration, or release-candidate testing. A build-only request still runs the repository's required checks.

Use CI enabled for the project. Reuse the run triggered by the push when available. Dispatch or retry through the verified CLI or connector when needed and authorized. Check the exact commit and every required job. A Vercel build establishes deployment build status and covers tests only when the build ran those tests. A preview or production deployment needs authorization for that destination. For this shared skills repository, GitHub Actions on `dev` remains the validation source and GitLab mirrors the verified revision.

## Mid-session instruction changes

A new explicit user instruction is active immediately, even when it changes
the plan or supersedes an earlier rule during a running session. At the next
turn or tool-action boundary, stop the old plan, convert the new requirement
into an acceptance criterion, reread the affected instructions and complete
relevant skills, rerun skill-router when scope changes, and update
skill-recall before continuing. Repeat after compaction, resume, or a harness
switch, and before each phase, commit, push, and completion report.

Do not assume every host reloads instruction files while a session is
running. Use the host-specific mechanism. Do not claim a reload unless it is
confirmed by the active host.
<!-- END SHARED SKILLS INSTRUCTIONS -->
