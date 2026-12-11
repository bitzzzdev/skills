<!-- BEGIN SHARED SKILLS INSTRUCTIONS -->
# OpenCode workspace rules

OpenCode automatically discovers the workspace-root AGENTS.md and applicable nested AGENTS.md files. This file is a dedicated supplement; the root AGENTS.md remains the canonical bootstrap.

Before any substantive task:
1. Read AGENTS.md and this file.
2. Read agent-self-awareness/SKILL.md and skill-router/SKILL.md from the synchronized shared skills repository.
3. Inventory all skills and record USE or SKIP with task-specific reasons. Read complete SKILL.md files and mandatory references for every USE skill.
4. Inspect git status, branch, remotes, recent commits, progress notes, and handoffs before editing.
5. Preserve all uncommitted work. Do not reset, clean, force-pull, or overwrite unrelated files.
6. Verify unfamiliar OpenCode features and configuration against https://opencode.ai/docs/ before using them.

OpenCode agent profiles belong in .opencode/agents/*.md. Do not confuse those executable agent definitions with this project-instruction supplement. Do not invent or change model/provider settings unless explicitly requested.

When the OpenCode Agent Skills Sync plugin is installed, treat its
[SHARED SKILLS UPDATE REQUIRED] prompt as an immediate instruction update.
Stop the stale plan, inspect and preserve local skills-repository changes,
synchronize from GitHub dev, refresh installed skills, rerun skill-router,
update skill-recall, and resume the original task. Do not dismiss the notice
or ask whether to perform routine synchronization.

The plugin checks the local shared skills clone against GitHub dev. It
interrupts active sessions after detecting missing remote commits and sends
an update prompt. Idle sessions receive the notice with their next user
prompt. The plugin never changes the skills checkout itself. Configure its
repositoryPath to the local clone as described in opencode-plugin/README.md.

<!-- BEGIN COMMON AGENT RULES -->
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
4. Route every task inline using these instructions as the skill router. Read the name and full frontmatter description of every available skill, tag each one USE or SKIP with a task-specific reason, and read the complete SKILL.md for every USE skill plus its required references. Treat a personal skill as available only if installed in the active harness. Do not load every skill body by default.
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
<!-- END COMMON AGENT RULES -->
<!-- END SHARED SKILLS INSTRUCTIONS -->
