---
name: bitzzdev
description: Personal Git identities, authentication preferences, repository conventions, and development workflow. Installed only with ./install.sh --personal and excluded from default installs.
personal: true
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Personal Git and development conventions

This skill records my personal Git identities, authentication preferences,
repository conventions, and development workflow. It applies to my personal
repositories and to organization repositories I maintain, including xehhq.

It is a personal skill. It is never installed by default. Use
./install.sh --personal to install it. It does not contain credentials,
tokens, or SSH private keys.

## Git identities

| Platform | Role | Username | Email |
| -------- | ---- | -------- | ----- |
| GitHub | Secondary | b itzzdev | b itzzdev@gmail.com |
| GitHub | Primary | b itzzzdev | b itzzzdev@gmail.com |
| GitLab | Primary | b itzzdev | b itzzdev@gmail.com |

## Git rules

- Use b itzzdev and b itzzdev@gmail.com as the canonical commit identity.
- Use repository-local Git configuration rather than modifying global settings
  unless the repository has no identity and a local one cannot be set.
- Use b itzzdev for GitHub authentication and b itzzzdev as an authorized
  fallback.
- Use b itzzdev for GitLab authentication.
- Inspect existing remotes, authentication, repository ownership, and
  permissions before making changes.
- Support personal repositories and organization repositories, including
  xehhq.
- Preserve existing repository ownership, names, history, and authorship.
- Synchronize GitHub and GitLab repositories using identical commits and
  branch histories.
- Push every new commit to both platforms when corresponding remotes exist.
- Never create unnecessary duplicate repositories.
- Never expose credentials, tokens, or SSH private keys.
- Never force-push or overwrite unrelated changes.
- Safely reconcile divergent branches.
- Do not attempt to bypass account restrictions or platform verification
  requirements.

## Development workflow

Use this branch lifecycle for projects without an explicitly defined
alternative:

- dev: Active development.
- pre-prod: Validated release candidate awaiting manual verification.
- prod: Stable production branch.

Use GitHub Actions exclusively for CI/CD. GitLab is used for source-code
synchronization because payment card verification is unavailable.

Never promote changes to prod or publish production releases without explicit
approval. Project-specific instructions take precedence over these personal
defaults.

## Activation conditions

Use this skill when the task involves committing, pushing, inspecting remotes,
configuring repository identity, reconciling branches, or choosing a branch for
development, pre-production, or production work.

## Execution requirements

1. Confirm the active branch and remote configuration before writing commits.
2. Set the repository-local user.name and user.email to b itzzdev and
   b itzzdev@gmail.com for commits made under this skill.
3. Push new commits to every configured remote that corresponds to a supported
   platform, using identical commits and branch histories.
4. Do not push to prod or create a production release without explicit user
   approval.

## CLI usage (gh and glab)

Authenticate before any push. Never store tokens in skill files or scripts.

GitHub (`gh`):

    gh auth login -h github.com
    gh auth status -h github.com
    gh repo view bitzzzdev/skills --repo bitzzzdev/skills

GitLab (`glab`):

    glab auth login
    glab auth status

Push every new commit to both platforms when corresponding remotes exist:

    git push origin dev
    git push gitlab dev

Check the GitHub Actions run for the exact commit SHA:

    gh run list --branch dev --commit <sha>
    gh run view <run-id>
    gh run watch <run-id>

Verify branch state and remotes before making changes:

    git remote -v
    git status --short --branch
    git branch -a

Safely reconcile divergent branches without force-pushing:

    git fetch origin dev gitlab dev
    git merge origin/dev   # or rebase, then push to both remotes

Never force-push or overwrite unrelated changes. Do not attempt to bypass
account restrictions or platform verification requirements.

## Error handling


- If a remote is unreachable, record the failure and continue with local work;
  push again when the remote is reachable.
- If branches diverge, reconcile by merging or rebasing rather than force
  pushing; never overwrite unrelated changes.
- If identity or permission inspection fails, stop and report the blocker
  instead of guessing an identity.

## Security considerations

- Never write credentials, personal access tokens, or SSH private keys into
  skill files, commit messages, or repository files.
- Prefer repository-local configuration to avoid leaking a global identity into
  unrelated repositories.
- Do not bypass platform verification or account restrictions.

## Completion and reporting

Report the branches and remotes used, the commit identity applied, whether
pushes to each remote succeeded, and any synchronization blocker between
GitHub and GitLab.
