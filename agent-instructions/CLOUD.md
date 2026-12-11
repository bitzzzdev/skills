<!-- BEGIN SHARED SKILLS INSTRUCTIONS -->
# Cloud tools and CI

Read this guide for work involving remote repositories, CI, deployment, or cloud services. Check the current environment before choosing a provider or running a remote command.

## Check access

For each provider the project uses, check whether its CLI exists, validate the active login for the remote's host, and confirm access to the exact repository, project, or team using a read-only query. When the installed skill inventory includes `bitzzdev`, use its account and mirror rules for the projects it covers.

| Provider | Login and target checks | CI evidence |
| --- | --- | --- |
| GitHub | `gh auth status --hostname HOST`, `gh api --hostname HOST user --jq .login`, and `gh repo view HOST/OWNER/REPO` | `gh run list --repo HOST/OWNER/REPO --commit SHA`, then `gh run watch RUN_ID --repo HOST/OWNER/REPO --exit-status` and inspect all required jobs. |
| GitLab | `glab auth status --hostname HOST`, `glab api --hostname HOST user` (read the username only), and `glab repo view -R HOST/GROUP/PROJECT` | Use `glab ci list` and `glab ci view` for the verified project. Match the pipeline SHA and ref before inspecting required jobs and traces. |
| Vercel | `vercel whoami` and `vercel project inspect PROJECT --scope TEAM` | Match the deployment to the requested revision, then use `vercel inspect DEPLOYMENT_URL --scope TEAM --logs` to inspect build status and logs. |

Use installed provider skills for command details, including Watson or another CI provider when the project's configuration identifies it. Find those skills by name and description in the active harness. Verify the provider's identity and target using its documented read-only commands. For Git pushes, separately check the actual Git transport and branch permissions. A CLI session or a public read alone cannot establish push access.

When a CLI is missing, signed out, or scoped to a different project, use a connected provider tool if it can verify the intended account and perform the operation. Use a non-interactive check, never print or copy tokens, and report the specific access failure if neither route works.

## Choose and verify CI

Use the project's workflow files and instructions to identify its development branch, configured jobs, and CI provider. Load `ci-watch` for remote verification and `cli-cicd-test` with `testing-strategy` for software changes. Choose `ci-cd-build-only` when only build or artifact verification is requested. Choose `ci-cd-maximum-testing` for comprehensive, integration, or release-candidate testing. A build-only request still runs the repository's required checks.

Use CI enabled for the project. Reuse the run triggered by the push when available. Dispatch or retry through the verified CLI or connector when needed and authorized. Check the exact commit and every required job. A Vercel build establishes deployment build status and covers tests only when the build ran those tests. A preview or production deployment needs authorization for that destination. For this shared skills repository, GitHub Actions on `dev` remains the validation source and GitLab mirrors the verified revision.
<!-- END SHARED SKILLS INSTRUCTIONS -->
