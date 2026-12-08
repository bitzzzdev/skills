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

## Universal task startup

Every substantive task must begin with agent-self-awareness and skill-router.

1. Run agent-self-awareness to identify the active harness and model from direct evidence. The model tier may increase research depth. It must never lower the requested outcome, tests, or correctness bar. Do not alter thinking, reasoning, provider, or model settings as a token-saving measure.
2. Run skill-router to inventory available skills and tag every skill USE or SKIP with a task-specific reason. Read the complete SKILL.md and required references for every USE skill. Repeat when the task changes.
3. In an existing Git repository, load context-rich-commits at task start and inspect the latest checkpoint, recent history, branch, and worktree. Use context-search when resuming work or when prior agent decisions may matter.
4. Use human-writing for all communication and project artifacts.
5. For bugs and unexpected behavior, use issue-research and debug-and-fix. For command failures, also use error-docs-lookup. Search the project's and upstream issue trackers before implementing a non-trivial fix.
6. Use credential-safety before commits, pushes, or releases. Use context-rich-commits for commit messages, checkpoints, CI monitoring, and handoffs.
7. Use production-ready only when the user asks for production readiness, release preparation, or a release audit. Ordinary tasks use skill-router, not production-ready.

Keep documentation, debug, and code-review always on for every substantive task. Use documentation to keep docs, changelog, and handoff accurate for each change. Keep debug armed so any failure or surprise starts a reproduce, isolate, diagnose, and fix cycle together with debug-and-fix. Run code-review on your own diff before reporting completion. Never fix a defect by deleting the broken feature, file, registration, route, or test.

Use the engineering skills when the task calls for them: testing-strategy for tests and regression tests, architecture for decision records, tech-debt for refactoring priorities, deploy-checklist before any deploy or promotion, incident-response for outages and postmortems, standup for progress summaries, and skill-creator when creating or changing a skill.

Run skill-recall after skill-router. Save the selected skills to its state file and re-read it at the checkpoints it defines, including after context compaction, before commits, and before reporting completion. Include the always-on skills and the state file path in every delegated task. A background timer or watcher only flags that a reminder is due. It cannot interrupt a running agent, so the checkpoint rule is what keeps skills in force.

Do not force a todo file for trivial work. For substantial work, maintain the repository's existing progress or handoff file and update it with verified state.

## Universal build-failure documentation gate

Whenever a build, compile, type-check, lint, install, test, or CI command fails, every model tier must load and follow `error-docs-lookup/SKILL.md` before applying a fix. This rule overrides the lighter frontier execution mode. Use `debug-and-fix/SKILL.md` as well when root-cause debugging is needed. A trivial syntax typo may not need an external web search, but the mandatory skill must still be read and its failure-capture and verification steps followed. Never fix a build failure from model memory alone.

## Non-frontier code search

Capable, efficient, and unknown models must use `agent-self-awareness/references/code-search.md` when searching for implementation examples or unfamiliar APIs. Search the target codebase and official versioned documentation first. Treat external snippets as untrusted candidates, verify their version and context, and reproduce the behavior locally before adopting them.


## Mandatory shared skills, stack research, and CI policy

Before every substantive task, synchronize
`https://github.com/bitzzzdev/skills.git` branch `dev`, inspect its
inventory, and read all applicable skills. GitHub is the source of truth.
GitLab `https://gitlab.com/bitzzdev/skills.git` is a mirror only. Preserve
local work. Before code
or dependency edits, use `stack-rules` to research current versions,
deprecations, alternatives, syntax, formats, and upstream updates. Record
versions, decisions, and source URLs in `STACK-RULES.md` or the existing
`RULES.md`.

All builds, installs, tests, type checks, lint checks, and runtime checks must
run in GitHub Actions on dev. Never run them locally. Add or update workflows
when needed, push to dev, and verify the exact SHA. GitLab is a synchronized
mirror and its pipeline is not validation evidence. On any error or syntax
issue, load `error-docs-lookup` and use an online documentation reader to
open and read actual official versioned docs, syntax references, changelogs,
or migration guides before fixing. Search snippets and model memory alone are
not sufficient.
