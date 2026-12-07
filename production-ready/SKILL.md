---
name: production-ready
description: Orchestrates release readiness when the user requests productionization, a release audit, or launch preparation. Uses skill-router to select relevant skills, audits code and release documentation, verifies CI, and prepares a safe release. It is not the universal skill router for ordinary tasks.
---

# Production Ready

A project is not finished when the code works. It is finished when someone else can install it, understand it, trust it, and see what changed. This skill directs the agent to orchestrate all other relevant skills in its toolkit to bring the codebase to a production-level release: recover prior agent context, changelog, documentation, terms and rules, followed by a multi-skill refresh pass that reruns tests, looks up errors in official documentation, evaluates search indexing, verifies writing style, and commits with full context.

Work on what the project actually has. Read the code and git history first, write second. Never invent features, versions, dates, company names, addresses, or legal facts. If a fact is unknown, leave a clearly marked placeholder like `[COMPANY NAME]` and list it in the final report.

## Check for skill folder updates

Before applying this skill, check whether the skill folder has updates:

1. Identify the directory where this skill is installed (such as `~/.copilot/skills/`, `~/.gemini/antigravity-cli/skills/`, `~/.claude/skills/`, or the active repository).
2. If the folder is inside a git repository, check git status:
   ```bash
   git -C <skill-folder> status --short --branch
   ```
3. When network access is available, check for upstream changes:
   ```bash
   git -C <skill-folder> fetch --dry-run
   ```
4. If updates are available, pull them before proceeding so you use the latest instructions. If the folder is not a git repository, proceed with the installed files.

## Skill routing

Use skill-router for the universal task inventory and USE/SKIP tags. Do not duplicate its inventory or make this release skill the selector for ordinary coding, debugging, research, or writing tasks.

For a production-readiness request:
1. Run skill-router and load every relevant skill.
2. Confirm that production-ready is itself relevant because the user requested a release or readiness audit.
3. Read the complete instructions for each USE skill and the references they require.
4. Record material USE/SKIP decisions in the final report.
5. Repeat routing when the release scope, project type, or discovered failures change.

Always apply agent-self-awareness at task start. Use human-writing for every project-facing text and communication before anything else. Use context-rich-commits for repository history, commits, checkpoints, CI monitoring, and handoffs. Use credential-safety before remote writes. None of these require disabling model reasoning or modifying local agent settings.

## Release orchestration

This skill coordinates a release. It does not replace the specialized instructions of other skills.

- agent-self-awareness: identify the active model and harness. Use the matching research protocol.
- human-writing: review every project-facing text and communication before anything else. Run the scanner on changed files. No assistant voice, no coaching, no checklist prose.
- skill-router: inventory skills and tag every skill USE or SKIP. Load all relevant skills.
- context-search: recover prior agent work when resuming an existing project.
- parallel-agent-orchestration: use only when independent work can be safely separated.
- persistent-goal-execution: preserve the complete release objective and verify every acceptance criterion.
- credential-safety: inspect worktree, staged changes, and commit range before remote writes.
- deep-research: inspect source and target behavior, integration, and licensing when porting functionality.
- issue-research, debug-and-fix, and error-docs-lookup: investigate defects and failed checks at their root cause.
- systematic-issue-sweep: search for related occurrences after identifying a repeatable defect pattern.
- human-writing: review all project-facing text and run the scanner on changed files.
- context-rich-commits: record decisions, changes, verification, and handoffs, then monitor CI for the exact pushed SHA using provider CLI tools:
  - **GitHub Actions:** `gh run view <run-id>` to inspect jobs, `gh run view <run-id> --log` for live logs, `gh run watch <run-id>` to poll until terminal.
  - **GitLab CI:** `glab pipeline view <pipeline-id>` to inspect jobs and logs.
- ponytail and ponytail-review: keep implementation simple without reducing behavior, then review the final diff.
- Domain skills: use only when the project and changed files match their domain.
- google-seo-skill: use only for public web pages that should rank in search. For private or internal sites, verify noindex and access controls.

Do not run unrelated skills merely to fill a checklist. The router records why each skill applies or does not apply.

## Workflow

### Step 0. Route skills

Run skill-router before the release audit. Inventory the available skills, tag every skill USE or SKIP with a reason, and read the complete SKILL.md of every USE skill plus its required references. Repeat routing when the project type, files, or release scope changes.

human-writing applies to every task's communication and artifacts before any other writing. Run it on commits, docs, comments, logs, progress files, and UI copy. No assistant voice, no coaching, no checklist prose.

### 0. Recover context and set the execution mode
Run self-awareness and context recovery before the audit. They are independent and can run in parallel:

```bash
python agent-self-awareness/scripts/detect_model.py
python context-search/scripts/find_agent_sessions.py --project <project-root> --brief
```

`agent-self-awareness` decides whether a research-first protocol is mandatory. If the model is capable, efficient, or unknown, read current official documentation and inspect the code before implementing. `context-search` recovers prior agent decisions and open work. Read `context-search/references/agent-stores.md` for session locations and `references/extraction.md` for the brief format.

Check git status, git log, and the named files before trusting any transcript. Record the execution mode, recovered brief, and what you verified in the final report.

### 0c. Parallelize independent work

Apply `parallel-agent-orchestration` after context recovery and before the audit when the task has two or more independent work streams. Build a dependency graph, delegate bounded research or implementation tasks with exclusive file ownership, and start safe long-running checks in the background. Continue coordinator work while those tasks run. Track every worker and process to completion, integrate changes under coordinator control, then run the required checks against the integrated repository. Keep dependent work sequential and do not create extra workers when coordination costs more than it saves. Read the full skill and its `references/parallel-workflows.md` before delegating or backgrounding work.

### 1. Audit
Run the audit script from the project root. It inspects the codebase, checks for missing, stale, or excluded files, verifies skill folder git status, and lists which skills to USE and which to SKIP:

```bash
python scripts/audit.py <project-root>
```

For personal, internal, or private repositories where consumer legal documents and public search indexing should be avoided:

```bash
python scripts/audit.py <project-root> --personal
```

When an explicit user override requests full corporate release documentation for an internal or private project:

```bash
python scripts/audit.py <project-root> --force-release
```

When the user explicitly opts out of legal documents:

```bash
python scripts/audit.py <project-root> --skip-legal
```

The script reports items organized into clear categories:
- **REQUIRED**: Essential documents and configurations missing for release.
- **RECOMMENDED**: Advisory best-practice files missing for release.
- **OPTIONAL**: Documents omitted because they do not apply to this project type or mode.
- **USER-EXCLUDED**: Documents omitted by explicit user decision.
- **STALE**: Existing files that are outdated or contain broken references.
- **OK**: Verified files that are present and up to date.
- **INFO**: Project scope, branch tracking, and git metadata.

### 2. Changelog
Create or update `CHANGELOG.md` following `references/changelog.md`. Source entries from `git log` since the last release tag and from the git diff, not from memory. Write for users: what they can now do or what behaves differently, not an internal list of moved files. Group under Added, Changed, Fixed, Removed, Security. Keep an `Unreleased` section at the top until a version release is cut.

### 3. Docs and README
Create or update the README and anything under `docs/`. Follow the checklist in `references/docs.md`. The standard: a newcomer can go from cloning to running in a few minutes using only the README. Always write as the project owner, never as an external assistant. Never leave assistant coaching, multiple-choice options, or reminders in README or docs (such as "The license is not selected yet. Choose one before publishing: ...").

Run every install and execution command you document. A command you did not run is an unverified guess, so either run it or mark it unverified. Update docs for every behavior mentioned in the changelog, and remove docs for removed features.

### 4. Terms, privacy, and community rules
Review `references/legal-and-rules.md` for complete outlines, codebase audit checklists, and decision trees covering the full corporate release suite:

1. **Terms of Service (`TERMS.md` or `TERMS_OF_SERVICE.md`)**: Covers eligibility, user accounts, acceptable use, user-generated content, intellectual property, third-party integrations, disclaimer of warranties, liability limits, termination, governing law, and dispute resolution.
2. **Privacy Policy (`PRIVACY.md`)**: Audits the real codebase for data collection (cookies, localStorage, session tokens, analytics, crash reporters, third-party APIs, authentication providers). Details data retention, user rights (GDPR/CCPA access and deletion), international transfers, and privacy contact information.
3. **License (`LICENSE`)**: Verifies an explicit license exists (MIT, Apache-2.0, GPL-3.0, BSD, or proprietary Commercial All Rights Reserved). Never guesses or changes an existing license without explicit authorization. If no license exists, ask the user in chat or write clean owner terms (`Copyright (c) [YEAR] [OWNER]. All rights reserved.`). Never commit assistant options lists or coaching instructions into the repository.
4. **Third-Party Credits and Attribution (`CREDITS.md` or `NOTICE`)**: Details third-party dependencies, open-source packages, fonts, media assets, and external APIs used by the project, including required copyright and license notices.
5. **Security Policy (`SECURITY.md`)**: Defines supported versions, private vulnerability reporting process, response timelines (SLA), security contact address, and safe harbor / responsible disclosure expectations.
6. **Contributing Guidelines (`CONTRIBUTING.md`)**: Explains local setup, branching rules, testing expectations, pull request workflows, and code review standards.
7. **Code of Conduct (`CODE_OF_CONDUCT.md`)**: Community and contributor standards based on established industry templates (such as Contributor Covenant 2.1).
8. **Changelog (`CHANGELOG.md`)**: Chronological release notes adhering strictly to Keep a Changelog and Semantic Versioning.
9. **Environment Template (`.env.example`)**: Documents all required environment variables without committing actual secrets.

Smart conditional rules for private projects and user preferences:
- **Private and internal projects**: The audit script automatically detects private projects from `package.json` (`"private": true`), `pyproject.toml`, or internal markers. By default, skip public-facing consumer terms, public privacy policies, and public community files. Focus on code quality, build verification, tests, credential safety, changelog, `.env.example`, internal README, and proprietary license notices.
- **Explicit user override (`--force-release`)**: If the user explicitly asks to make a private project production-ready, or requests release documents, generate the full corporate suite tailored for commercial/internal software (commercial terms, internal security policy, third-party attribution notices, proprietary license).
- **User opt-out / denial**: If the user denies or opts out of any legal file (such as "skip terms", "no license needed", "don't add privacy policy", or passes `--skip-legal`), immediately honor the decision, skip generation, and document the omission in the audit report as user-excluded rather than missing.

State plainly in the report that generated terms and privacy text are starting drafts that need legal review before launch. Do not claim legal compliance.

### 5. Skill selection and routing
Read `references/skill-selection.md` and confirm the project type from the audit output:
- **Web project needing search ranking**: USE `google-seo-skill` (or `references/seo.md`).
- **Personal web project, internal tool, staging site, or no indexing desired**: SKIP `google-seo-skill`. Verify that `noindex` tags or robots disallow rules protect the site from search crawlers.
- **Native mobile, desktop, mod, shaderpack, bot, or library**: SKIP SEO skills. Prepare store listing copy, mod registry text, or package metadata instead.
- **Domain skills**: If `android-app-dev`, `minecraft-fabric-mod`, `iris-shaderpack-dev`, or `threejs-awwwards-site` apply and are installed, invoke them for domain-specific checks and verification.
- **Engineering skills**: Use `deploy-checklist` before promotion, `testing-strategy` for the release test plan and regression coverage, `tech-debt` when the release review needs a maintenance backlog, and `incident-response` if a release causes an outage. Follow `references/skill-selection.md`.
- **Ponytail skills**: Follow `references/skill-selection.md`. Use `ponytail` to keep implementation to the smallest complete change, `ponytail-review` to review the resulting diff, and `ponytail-audit` for a whole-repository code audit. Use `ponytail-debt` when the repository contains `shortcut:` or legacy `ponytail:` comments. Use `ponytail-gain` only when upstream benchmark results are relevant, and `ponytail-help` only when Ponytail commands or levels need explanation.

### 6. Multi-skill release pass

1. **Skill inventory**: run skill-router, record the USE/SKIP matrix, and load the complete instructions for every relevant skill.
2. **Skill update check**: inspect the installed skills checkout and pull updates only when the user's repository policy permits it.
3. **Model and context**: run agent-self-awareness; use context-search when resuming prior work. Verify recovered facts against the current worktree and Git history.
4. **Objective and parallel work**: use persistent-goal-execution; use parallel-agent-orchestration only for independent work with exclusive file ownership.
5. **Writing first**: run human-writing before any other writing task. Review every project-facing text and communication with human-writing rules. Run human-writing/scripts/scan.py on every changed text file. Fix hard findings and review soft warnings manually. No assistant voice, no coaching, no checklist prose.
6. **Security**: run credential-safety before commits or pushes. Check secrets in changed files and the complete commit range.
7. **Research and implementation**: use deep-research for copied or ported functionality. Use issue-research, debug-and-fix, and error-docs-lookup for defects and failed checks. Use systematic-issue-sweep when the issue pattern can recur.
8. **Domain checks**: invoke only the domain skills matching the actual project and changed files.
9. **Implementation review**: use ponytail for behavior-preserving simplicity and ponytail-review after the final code change. Use ponytail-audit only for a repository-wide code-quality audit.
10. **Search visibility**: use google-seo-skill for public sites intended to rank. For personal or internal sites, verify noindex directives and authenticated access.
11. **Release audit**: rerun scripts/audit.py. Resolve required and stale items or document genuine blockers.
12. **Commit, push, and CI**: follow context-rich-commits and references/ci-watch-loop.md. Push to dev when authorized. Watch every required job for the exact pushed SHA using provider CLI tools:
  - **GitHub Actions:** `gh run view <run-id>` to inspect jobs, `gh run view <run-id> --log` for live logs, `gh run watch <run-id>` to poll until terminal.
  - **GitLab CI:** `glab pipeline view <pipeline-id>` to inspect jobs and logs.
  - **Vercel:** `vercel ls` to list deployments, `vercel inspect <deployment-url>` for build logs.
  - **Netlify:** `ntl status` or `ntl open:deploy` to view deploy status and logs.
  - **Heroku:** `heroku builds --app <app>` to list builds,
    `heroku builds:info <build-id>` for build details.
  - **Cloudflare Pages:** `wrangler pages deployment list` to list deployments,
    `wrangler pages deployment view <id>` for details.

Repair failures and repeat. Walk deploy-checklist before promoting. Promote only after the exact candidate SHA has passing required CI and the user has explicitly authorized the production target. An explicit conditional instruction to promote only after CI passes counts as authorization for that condition. Never bypass branch protection or force-push.
13. **Checkpoint**: record the final repository state, verified commands, CI run, production promotion state, and remaining work in a checkpoint and progress handoff.

### 7. Report
Provide a concise, factual summary:
- Files created or updated.
- User-excluded documents if legal files were omitted by user decision.
- Placeholders the user must fill in ([COMPANY NAME], [CONTACT EMAIL], [JURISDICTION], [SECURITY EMAIL], [EFFECTIVE DATE]).
- Skill relevance check: the inventory source, each skill marked USE or SKIP with a reason, and confirmation that every USE skill's `SKILL.md` was read.
- Token optimizer: agents and config files changed, thinking state read back after the change, backups made, any agent where thinking could not be turned off, and the final state of `.progress.md`.
- Skills used and skills skipped, each with a brief reason.
- Execution mode: model tier and evidence source, plus the research protocol applied when the model was not frontier class.
- Recovered prior context: agents and stores checked, sessions found, and what was verified against git and tests.
- Search indexing status: confirmed public indexing checklist or verified personal/internal `noindex` protections.
- Commands run and verification results (mark anything unverified as "not verified").
- Open observations (such as missing test suites or upstream dependencies).
- Legal review reminder if terms or privacy policies were drafted.

## Rules that keep this honest

- Check which skills are relevant every time, the same way `agent-self-awareness` runs every time. Do not rely on memory of the skill list, and do not stop at the skills named in this file. Read the full `SKILL.md` of each relevant skill before using it, and report the USE and SKIP decisions.
- The current worktree, git history, and test output outrank every recovered transcript. Use `context-search` to find prior work, then verify each claim against the repository before acting on it.
- When the model is capable, efficient, or unknown, research comes before implementation. Use `agent-self-awareness` to set the mode, then read official docs and inspect the code instead of guessing. A lower tier raises the evidence bar; it never lowers the deliverable.
- Eradicate issues workspace-wide: When any bug, typo, anti-pattern, or inconvenience is pointed out by the user or identified during tests, sweep the entire codespace using `systematic-issue-sweep` to ensure the issue pattern is not repeated anywhere else.
- Write as the project owner: All documentation, README entries, comments, and licenses must speak with the direct voice and authority of the repository creator or maintainer. Never include assistant meta-instructions, advice to the developer, or multiple-choice checklists in committed deliverables.
- Version numbers and dates come from the manifest, tags, and git, never from guesses. Use today's system date for release headings.
- Do not bump the version or tag a release unless the user asked. Put changes under `Unreleased` otherwise.
- Do not delete existing legal text. Extend or flag it.
- Never put secrets, tokens, or personal emails found in the repository into public docs.
- Match existing project voice, formatting, and file layout before applying templates.


## Mandatory GitHub Actions only verification

## Mandatory GitHub Actions only verification

This policy overrides any earlier instruction in this skill that suggests
running a build, install, test, type check, lint check, or runtime check
locally. Never execute those checks on the local machine. Configure or update
GitHub Actions on the development branch, push the change, and verify the
exact commit SHA through the GitHub Actions run. Read CI logs and source files
to diagnose failures. Use `error-docs-lookup` to open and read current
official online documentation before fixing syntax, build, dependency, or API
errors. Push root-cause repairs to dev and re-watch each new SHA. GitLab mirror
pipelines and local command output are not verification evidence.
