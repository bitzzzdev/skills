---
name: deploy-checklist
description: Pre-deployment verification checklist. Use when about to ship a release, deploy a change with database migrations or feature flags, verify CI status and approvals before going to production, promote dev to main or a production branch, or document rollback triggers ahead of time.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Deploy Checklist

Generate and walk a pre-deployment checklist before anything is shipped or promoted. Tick an item only after you have seen the evidence for it. Never tick an item from memory or from an earlier run.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `deploy-checklist`.

## When to use

Before every deploy, release, or promotion from a development branch to a production branch, including routine ones. For a full release audit with public documents and legal review, use `production-ready` as well.

## Checklist

```markdown
## Deploy checklist: [service or release]
**Date:** [date] | **Deployer:** [name] | **Commit:** [full SHA]

### Pre-deploy
- [ ] CI passed for the exact commit being shipped, not an earlier one
- [ ] Changes reviewed (use code-review on the diff)
- [ ] No known critical bugs in the release
- [ ] Credential check done before the push (credential-safety)
- [ ] Database migrations tested, with a tested rollback (if applicable)
- [ ] Feature flags configured with a safe default (if applicable)
- [ ] Rollback plan written, with the previous good commit recorded
- [ ] Changelog and docs match what ships
- [ ] Owner of the target has authorized the production target

### Deploy
- [ ] Deploy to staging or the development branch and verify
- [ ] Run smoke tests
- [ ] Deploy to production, with a canary if available
- [ ] Watch error rates and latency for 15 minutes
- [ ] Verify the key user flows

### Post-deploy
- [ ] Metrics are nominal
- [ ] Release notes updated
- [ ] Stakeholders notified
- [ ] Related tickets closed

### Rollback triggers
- Error rate above [X] percent
- P50 latency above [X] ms
- [Critical flow] fails
```

## Rules

- CI evidence means a finished run for the exact commit SHA that will ship. Use `ci-watch` or provider CLI tools to read it:
  - **GitHub Actions:** `gh run view <run-id>` to inspect jobs, `gh run view <run-id> --log` for live logs.
  - **GitLab CI:** `glab pipeline view <pipeline-id>` to inspect jobs and logs.
  - **Vercel:** `vercel ls` to list deployments, `vercel inspect <deployment-url>` for build logs.
  - **Netlify:** `ntl status` or `ntl open:deploy` to view deploy status and logs.
  - **Heroku:** `heroku builds --app <app>` to list builds,
    `heroku builds:info <build-id>` for build details.
  - **Cloudflare Pages:** `wrangler pages deployment list` to list deployments,
    `wrangler pages deployment view <id>` for details.

Use whichever CLI tool gets the job done for the platform. A run that is still
queued, or that belongs to a different commit, is not a pass.
- All builds, installs, tests, type checks, lint checks, and runtime checks
  run in GitHub Actions on dev. Never run them locally.
- GitLab is a synchronized mirror when configured. Its pipeline is not
  validation evidence.
- If CI is red, stop. Fix the root cause with `debug-and-fix`. Do not skip a job, weaken a check, or delete a failing test to get a green run.
- Promote only the commit that passed. Do not add changes between the passing run and the promotion.
- Decide the rollback triggers before deploying, not during.
- Add steps for the situation: a database migration adds backup and rollback checks, a feature flag adds flag verification, and a breaking API change adds consumer notification.
- When connectors for source control, CI, or monitoring are available, pull the release diff, read pipeline status, and pre-fill thresholds from current baselines.
- In an incident during or after a deploy, switch to `incident-response`.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.


## GitHub Actions only verification

This policy overrides any earlier instruction in this skill that suggests
running a build, install, test, type check, lint check, or runtime check
locally. Never execute those checks on the local machine. Configure or update
GitHub Actions on the development branch, push the change, and verify the
exact commit SHA through the GitHub Actions run. Read CI logs and source files
to diagnose failures. Use `error-docs-lookup` to open and read current
official online documentation before fixing syntax, build, dependency, or API
errors. Push root-cause repairs to dev and re-watch each new SHA. GitLab mirror
pipelines and local command output are not verification evidence.
