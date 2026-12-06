---
name: ci-watch
description: >
  Guides an agent to monitor CI/CD after every push and, when a run fails,
  immediately diagnose and fix the root cause, then re-watch the repaired
  commit until required checks pass. Use it after every push to a shared
  branch, when CI is red or queued, when a required check is missing or
  skipped, and before promoting any branch to production. Near misses: a
  local test run with no remote CI, a lint check that is not part of CI, or
  a general "watch this repo" request with no push and no commit SHA.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# CI/CD Watch

A push is not a finished change. The change is finished only when CI/CD for
the exact pushed commit reaches a verified terminal success state. This skill
guides you to watch CI/CD after every push, detect failure immediately, fix
the root cause, push the repair, and re-watch until required checks pass or
until a genuine external blocker stops progress.

## Why continuous monitoring matters

CI/CD can fail after a push succeeds. A green push badge means only that the
pipeline started, not that it passed. Required checks can be skipped,
omitted, or never created. Watching the exact commit SHA, not a moving
"latest pipeline" pointer, is the only reliable evidence that the change is
safe to promote.

## 1. Record the push and identify CI

Immediately after every push, record:

- The branch pushed
- The full commit SHA
- The CI provider and workflow(s) that should run for that branch and commit

Inspect repository workflow files and branch/path filters. Do not assume a
pipeline exists.

## 2. Find the run for the exact SHA

Find the pipeline or workflow run associated with that exact commit SHA.
Do not watch only a moving "latest pipeline" pointer, because newer commits
may arrive and change what "latest" means.

Use whatever CLI tool gets the job done for the platform:

- **GitHub Actions:** `gh run list --branch <branch> --commit <sha>` then
  `gh run view <run-id>` to inspect jobs and logs.
- **GitLab CI:** `glab pipeline list --commit <sha>` then
  `glab pipeline view <pipeline-id>` to inspect jobs and logs.
- **GitLab (alternate):** `glab ci list --commit <sha>`.
- **Vercel:** `vercel ls` to list deployments, `vercel inspect <deployment-url>` to
  view build details and logs.
- **Netlify:** `ntl status` or `ntl open:deploy` to view deploy status and logs.
- **Heroku:** `heroku builds --app <app>` to list builds,
  `heroku builds:info <build-id>` for build details.
- **Cloudflare Pages:** `wrangler pages deployment list` to list deployments,
  `wrangler pages deployment view <id>` for details.

Use whichever CLI tool is installed and matches the CI platform. If more than one
is available, use the one that gives the clearest evidence for the exact commit SHA.

If no run appears immediately, poll for creation at a reasonable interval.
Check whether the push is excluded by trigger rules, workflows are disabled,
permissions are missing, or the provider has not scheduled the run yet.

## 3. Watch until terminal state

While the run is queued, pending, running, or waiting for a runner, keep
monitoring it. Use provider CLI watch commands or the connected CI
integration. Avoid tight polling loops.

- **GitHub Actions:** `gh run watch <run-id>` (polls until terminal) or
  `gh run view <run-id> --log` for live logs.
- **GitLab CI:** `glab pipeline view <pipeline-id>` to check status and
  poll periodically.
- **Vercel:** `vercel inspect <deployment-url>` for live build logs.
- **Netlify:** `ntl open:deploy` to open the deploy dashboard and view logs.
- **Heroku:** `heroku builds:watch --app <app>` to watch build progress.
- **Cloudflare Pages:** `wrangler pages deployment view <id>` for build status.

Inspect all jobs and stages. A green top-level status is not enough if
required checks were skipped, omitted, or never created.

## 4. Treat outcomes correctly

| CI state | Action |
|---|---|
| queued, pending, running, waiting for resource | Continue watching |
| success / completed successfully | Inspect required jobs; verify exact SHA matches branch head |
| failed / failure / action_required | Inspect failed jobs and logs; fix root cause |
| canceled / skipped / manual / blocked | Not a pass. Determine why and whether a permitted action resolves it |
| no pipeline found | Check trigger rules, branch filters, provider config, permissions, scheduling delay |
| pipeline failed before any job starts | Treat as CI orchestration, account, runner, or configuration blocker |

Treat only a completed successful run for the exact SHA, with all required
jobs passed, as verified CI success.

## 5. On failure: diagnose and fix immediately

When CI fails:

1. Retrieve the failed job's full log or trace, not just the summary badge.
2. Identify the first causal error. Later failures may be consequences.
3. Classify the failure: source defect, test regression, dependency or
   lockfile issue, workflow syntax/configuration, unavailable runner,
   provider outage, permission/identity problem, secret or variable problem,
   or external service failure.
4. Fix the root cause in the repository:
   - Source/test defects: reproduce locally, fix root cause, add regression
     coverage, run focused tests plus the full relevant suite.
   - Workflow/config defects: validate syntax, confirm branch/path rules and
     required jobs.
5. Commit the fix and push it to the same intended branch.
6. Record the new SHA and return to step 2. Watch the new run to completion.

Retry a failed job without a code change only when logs show a transient
infrastructure failure and retrying is safe. Do not use retries to hide
deterministic failures. Do not repeatedly retry the same deterministic
failure.

If the repair needs a secret, permission, identity verification, runner,
external service, or human approval that is unavailable, record the blocker
and the exact action needed. Do not force-push, rewrite pushed history,
bypass required checks, disable failing tests, or push to a protected
production branch to evade CI.

## 6. Before promoting to production

After the final passing run, verify that the passing pipeline SHA equals the
branch head being promoted or reported as complete. Walk `deploy-checklist`
before any production promotion. Promote only after the exact candidate SHA
has passing required CI and the user has explicitly authorized the production
target.

## Output template

When monitoring CI/CD, report:

- Branch and exact commit SHA being watched
- CI provider and pipeline/run URL or ID
- Current status (queued/running/failed/success)
- Required job results (passed/failed/skipped/missing)
- Any failure root cause and repair commit SHA
- Next action (keep watching, fixing, blocked, or verified ready for
  promotion)

## Examples

After pushing to dev:

- "I pushed commit abc123 to dev. Watch the GitHub Actions run until the
  Validate skills job passes."
- "CI failed for commit def456. Inspect the failed job log, fix the root
  cause, push the repair, and re-watch."

On failure:

- "The build job failed because of a missing dependency. I will read the
  error-docs-lookup skill, fix the manifest, commit, push, and watch the
  new run."

Before production:

- "CI passed for commit ghi789 on dev. The pipeline SHA matches the branch
  head. I will walk deploy-checklist before any production promotion."

## Safety

Never report "CI passed" based on a successful push, a queued run, a green
badge for a different SHA, a partial job set, or a pipeline that never
started. A blocked, missing, canceled, skipped, or never-started pipeline is
not a pass. Apply `credential-safety` before any push. Never bypass branch
protection or required checks.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill
set is still correct. Read any newly relevant skill's `SKILL.md` and
re-check the USE/SKIP decision. This keeps the skill loop closed so no
relevant skill is forgotten.
