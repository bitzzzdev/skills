---
name: bitzzdev
description: Personal Git identities, GitHub and GitLab authentication, mirror discovery, development pushes, and CI. Activate for repository and remote work when explicitly installed.
personal: true
---

# Personal Git and development conventions

This skill applies to the personal repositories for these accounts and to
organization repositories I maintain, including xehhq, where the project
rules allow it. Install it with `./install.sh --personal`. Use the refreshed
installed copy when the shared source has been synchronized.

| Platform | Account | Use |
| --- | --- | --- |
| GitHub | `bitzzzdev` | Primary repository owner |
| GitHub | `bitzzdev` | Authorized alternate login when it has access to the target |
| GitLab | `bitzzdev` | Mirror repository owner and login |

For commits under this workflow, use the repository-local identity
`bitzzdev <bitzzdev@gmail.com>` unless the project already specifies an
identity. Preserve existing ownership, commit authorship, and Git history.
Use the project's development branch. For projects without a documented
branch lifecycle, use `dev` for development, `pre-prod` for the release
candidate, and `prod` for production. Promotion or a release requires
authorization for its destination.

## Check for skill folder updates

Find the installed copy and its shared skills checkout. Run
`git status --short --branch` in the checkout, and use
`git fetch --dry-run origin dev` when the network is available. Read the
current GitHub dev copy without overwriting local edits. If the installed
copy has no Git checkout and the shared source is unavailable, use the
installed files and record that the update check was unavailable.

## Find and verify mirrors

1. Read the cloud and CI section of the active workspace instructions. Check CLI availability and verify the
   active account for each Git provider in scope. For GitHub and GitLab, use
   the documented `gh` and `glab` auth and identity checks against the
   actual host. Check the scoped repository and write permission separately.
   A matching account name does not grant access to an organization.
2. Inspect the branch and each configured remote's fetch and push URLs
   (`git remote get-url --all REMOTE` and
   `git remote get-url --push --all REMOTE`). Check known mirror mappings
   and repository documentation. For personal repositories, look up the
   current repository slug under GitHub `bitzzzdev` and GitLab `bitzzdev`
   even when one remote is missing locally. Use a connected provider tool
   when its verified target and capabilities cover the operation.
3. Confirm each destination is the same project through an explicit mirror
   mapping, repository metadata, or matching branch history under the
   expected owner. A same-name repository, fork, or unrelated history is
   insufficient. For organization projects, use their documented namespace
   mapping. If an installed Bitbucket or other provider skill applies, use
   its documented access checks for confirmed project mirrors.
4. Use the verified push URL directly if a mirror is missing from Git
   configuration. Deduplicate destinations. If a service responds with
   denied or ambiguous access, record that separately from a confirmed
   missing repository. Leave unknown repositories untouched.

## Push and verify

Once a development push is authorized, push the same local commit to the
same development branch on each confirmed mirror with write access. Check
the actual Git transport first. Fetch or query each target ref and verify
that the new commit can fast-forward its existing tip. For divergence,
preserve both histories and reconcile on the development branch before
retrying. Avoid force pushes, ref deletions, and pushing all branches or tags.

Use an explicit refspec such as
`git push REMOTE SHA:refs/heads/BRANCH`. Do not create duplicate repositories
or copy a patch into a new commit and report SHA parity. When the project
validates the primary first, wait for its required CI before mirroring
that SHA. For this skills repository, verify GitHub Actions on GitHub
`dev` first. Other projects use the CI providers specified by their own
rules, including GitLab or Vercel when configured.

Query each destination again with
`git ls-remote REMOTE refs/heads/BRANCH` or the provider's branch API.
Report the verified branch SHA for each destination, the CI evidence, and
any missing, denied, or diverged mirror. Retry only pending destinations
when access is restored. Keep credential values out of output and files.
