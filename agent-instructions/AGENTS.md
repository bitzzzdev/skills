<!-- BEGIN SHARED SKILLS INSTRUCTIONS -->
# Shared agent workflow

This file is the workspace-wide bootstrap for agents that discover AGENTS.md. Read it before substantive work. Read the dedicated root guide for the active harness when one is listed below.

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

Read [CLOUD.md](CLOUD.md) before remote repository, CI, or cloud work.
If the personal `bitzzdev` skill is installed, load it for remote and
repository work, including read-only account and mirror discovery.

## Mandatory startup

1. Read the project's existing instructions, including applicable nested instruction files and RULES.md. Preserve project-specific requirements unless they conflict with the user's current explicit request.
2. Identify the active harness and model from direct evidence. Never guess.
3. Synchronize the shared skills repository from GitHub https://github.com/bitzzzdev/skills, branch dev. GitLab https://gitlab.com/bitzzdev/skills is a mirror only. Preserve local changes and never reset or force-pull.
4. Read agent-self-awareness/SKILL.md and skill-router/SKILL.md completely. Inventory every available skill, mark each USE or SKIP with a task-specific reason, then read every selected SKILL.md and its mandatory references in full.
5. Inspect repository status, branch, remotes, recent commits, progress notes, TODOs, and prior-agent handoffs before editing.
6. Load the task-specific skills and follow their prerequisites. Re-run routing when task scope, technology, files, or failure type changes.

## Agent-specific root guides

Read the matching supplement as well as this file:
- OpenCode: OPENCODE.md
- Codex: CODEX.md
- GitHub Copilot: COPILOT.md
- Cursor: CURSOR.md
- Kiro: KIRO.md
- Claude Code: CLAUDE.md is loaded as its native project instruction file.
- Gemini CLI: GEMINI.md is loaded as its native context file.

Native discovery locations are installed separately where each agent expects them. A supplemental root file is not assumed to be auto-discovered unless the native instruction file tells the agent to read it.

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
<!-- END SHARED SKILLS INSTRUCTIONS -->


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
