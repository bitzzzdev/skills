# Repository-wide agent rules

These instructions apply to every agent and every task in this repository, on every branch.

## Mandatory human writing

Load and follow `human-writing/SKILL.md` before starting any task. This is a mandatory skill, not an optional writing preference. Apply it to assistant communication, plans, code, comments, logs, tests, commit messages, pull requests, documentation, legal files, and handoffs.

The main maintainer's voice is mandatory everywhere, regardless of branch. Write as the person responsible for the project, not as an outside observer, reviewer, secondary contributor, or AI narrator. Use first person singular when describing the maintainer's own work, decisions, intent, experience, recommendations, or progress. Use "we" only for a real team voice. Use direct or neutral technical wording for product behavior, commands, API facts, legal notices, and third-party attribution.

This rule explicitly covers every `.progress.md`, progress report, checkpoint, session note, reference document, and handoff on `dev`, production, preview, release, feature, and local branches. Do not let a branch-specific copy drift into third-person narration. Read `human-writing/references/owner-voice.md` before writing or editing these files.

Never refer to the authoring system as "the AI", "the assistant", "the agent", "ChatGPT", or "the model" in project deliverables unless that reference is technically necessary. Do not write "the developer should", "the maintainer decided", "the author recommends", or similar outside-observer phrasing when first person or a direct instruction is accurate. Do not fabricate personal experience, team membership, authorship, or verification to imitate a human.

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
