# Skill workflow updates

## Universal skill routing

skill-router is the task-level selector. It inventories available skills, tags each one USE or SKIP with a reason, and loads the complete instructions for every relevant skill. It runs at the start of substantive tasks and whenever scope changes.

production-ready is no longer the universal selector. Use it only for release readiness, productionization, or release audits.

## Upstream issue research

issue-research checks project and upstream GitHub or GitLab issue trackers, pull requests, discussions, maintainer comments, and release notes before a bug fix is implemented. It is paired with debug-and-fix and error-docs-lookup.

## Model awareness and Git history

agent-self-awareness runs at the start of every substantive task. It identifies the active harness and model from direct evidence. Model tier affects research depth, not the correctness bar.

context-rich-commits is used when starting work in an existing Git repository and whenever committing, pushing, checkpointing, monitoring CI, or handing off work.

## Behavior-preserving simplicity

The local Karpathy and Ponytail guidance now defines minimalism as the least complex implementation that fully fixes the root cause and preserves required behavior. Removing a broken file, registration, module, route, dependency, test, or CI step to silence an error is not a valid fix.

The original upstream Karpathy snapshot remains unchanged under andrej-karpathy-guidelines/upstream/. The root skill and CLAUDE.md contain the local adaptation.

## Engineering skills

architecture, deploy-checklist, incident-response, standup, tech-debt, and testing-strategy complete the engineering set. skill-router loads each one when the task matches. deploy-checklist applies before every promotion to a production branch and requires evidence for the exact commit. testing-strategy applies to every defect fix that needs a regression test.

## Creating and changing skills

skill-creator guides creating, testing, improving, and packaging a skill. It adds the repository rules: the update check, no dashes or emoji, the validator, the README catalog, the changelog, and updates to skill-router and skill-recall.

## Workspace rules

workspace-rules guides an agent to create, read, and commit a workspace-specific rules file named RULES.md at the repository root. It covers reading the rules before work, saving conventions and decisions to RULES.md, and committing and pushing the file to git.

## Modrinth rules

modrinth-rules guides an agent to check a Minecraft mod project against
Modrinth's Content Rules and Terms of Use before publishing, with a focus on
generative AI usage. It covers Section 6 AI disclosure and prohibited-content
rules, content disclosures, and a go/no-go recommendation for public publishing.

## CLI/CI-CD test

cli-cicd-test guides an agent to test a CLI or software project on CI/CD:
ensure the software launches, run every exported or public function, and
exercise function combinations. It covers project inspection, launch
verification, per-function testing, combination testing, and adding tests to
CI/CD.



## Mandatory stack research and remote CI

stack-rules is mandatory for every substantive project task. Before code
edits, research current runtime and dependency versions, deprecations and
replacements, syntax and format changes, upstream releases, and migration
guidance. Record the checked versions, decisions, and sources in
`STACK-RULES.md` or the existing `RULES.md`.

error-docs-lookup is mandatory whenever an error, syntax issue, build failure,
or API problem occurs. Open and read official online documentation with the
documentation reader, not only search snippets.

ci-watch and cli-cicd-test are mandatory for software changes. Run all builds,
installs, tests, type checks, lint checks, and runtime checks in GitHub Actions
on dev, never locally. Watch the exact SHA and repair failures through new dev
commits. GitLab mirrors do not replace GitHub Actions validation.


## Expanded software CI and functional testing

I expanded `cli-cicd-test` to cover every software project, not only CLI
programs. It now requires a feature-to-test map, CI on development pushes,
automated tests for every public behavior, and a non-interactive CLI or
headless test harness. CLI products must exercise all commands and flags.
GUI and mobile products use headless browser, emulator, API, or integration
tooling instead of meaningless flags.
