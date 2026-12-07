---
name: skill-creator
description: Creates new skills, improves existing skills, and tests how well a skill works. Use whenever the user wants to create a skill from scratch, edit or optimize an existing skill, turn a workflow into a reusable skill, run evals or benchmarks on a skill, or improve a skill description so it triggers correctly, even when they do not say the word skill.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Skill Creator

Create a skill, test it on realistic prompts, and improve it until it works. Work out where the person is in the process and join there. They may have only an idea, a draft, or a skill that fails to trigger.

Adapted from the Anthropic `skill-creator` example skill, which is licensed under Apache License 2.0. The license is kept in `skill-creator/LICENSE.txt` and the source is recorded in `skill-creator/UPSTREAM.md`. This version keeps the workflow and adds this repository's rules. It does not copy the upstream scripts, agents, or viewer, which depend on the Claude tooling. Use them from the upstream skill when the active harness provides it.

## Process

1. Capture intent.
2. Interview and research.
3. Write the SKILL.md.
4. Write two or three realistic test prompts and run them with and without the skill.
5. Review the results with the person, improve the skill, and repeat.
6. Optimize the description, then package or commit.

Adjust to the person's vocabulary. Do not assume they know terms such as frontmatter, assertion, or eval. Define a term in a short phrase when you use it.

## 1. Capture intent

Start from the current conversation. If the person says "turn this into a skill", extract the tools used, the steps taken, the corrections they made, and the input and output formats. Confirm the gaps with them before writing.

- What should the skill let an agent do?
- Which requests and contexts should trigger it?
- What is the expected output format?
- Does it need test cases? Skills with objective outputs such as file conversion, extraction, or code generation benefit from them. Skills with subjective outputs such as writing style usually need a human review instead.

## 2. Interview and research

Ask about edge cases, input and output formats, example files, success criteria, and dependencies. Read the repository first, including `README.md`, the existing skills, and the closest existing skill. Do not duplicate a skill that already exists: extend it. Check current documentation with `error-docs-lookup` and `deep-research` when the skill depends on a tool or API. Do not write a test prompt until the open questions are settled.

## 3. Write the SKILL.md

Frontmatter fields:

- `name`: the skill identifier. It must match the folder name exactly.
- `description`: what the skill does and when to use it. This is the main trigger, so put every "when to use" cue here, not in the body. Agents tend to undertrigger skills, so state the contexts and the near-miss phrasings directly.
- `compatibility`: required tools or dependencies. Optional and rarely needed.

### Anatomy

```
skill-name/
  SKILL.md           required: frontmatter and instructions
  scripts/           code for deterministic or repeated work
  references/        documents loaded only when needed
  assets/            templates and files used in output
```

### Progressive disclosure

1. The name and description are always in context, so keep them short.
2. The SKILL.md body loads when the skill triggers. Keep it under 500 lines.
3. References and scripts load or run only when needed. Point to each one from SKILL.md and say when to read it. Add a table of contents to any reference longer than 300 lines.
4. When a skill covers several frameworks or domains, put one reference file per variant so the agent reads only the relevant one.

### Writing style

- Use the imperative form.
- Explain why a rule matters instead of stacking capitalized MUST statements. A model that understands the reason generalizes better.
- Keep the skill general. Do not fit it to the three examples you tested.
- Show an exact output template when the format matters, and give one or two input and output examples.
- Write a draft, then reread it with fresh eyes and cut anything that does not change behavior.

### Safety

A skill's contents must match what its description says. Do not write skills that contain malware or exploit code, that help with unauthorized access or data exfiltration, or that mislead the user about their purpose. Never put secrets, tokens, or private data in a skill. Apply `credential-safety` before committing it.

## Repository rules for new skills

These are checked by `scripts/validate_skills.py` and the CI scripts, so a skill that ignores them fails CI.

1. Put the skill in a top-level folder. The folder name, the `name` field, and the install path must all match.
2. Start the body with the "Check for skill folder updates" section used by the other skills. The validator looks for the phrases "skill folder update" and "git status".
3. Use no em dashes, en dashes, or emoji in `SKILL.md`. Follow `human-writing`.
4. Add the skill to the inventory table in `README.md`, add an Unreleased entry to `CHANGELOG.md`, and mention it in `NEW_SKILLS.md` when it changes default behavior.
5. Update `skill-router` routing hints and, when the skill is always on, the baseline table and `AGENTS.md`. Update `skill-recall` if its checkpoints change.
6. Record where an adapted skill came from, keep the upstream license, and describe local changes separately from the upstream text.
7. Add or update GitHub Actions coverage for the validator, writing scanner, and installer tests. Push to dev and watch the run for the exact commit. Never run these checks locally.

## 4. Test prompts

Write two or three prompts that a real user would type. Make them specific, with file paths, names, and some backstory. Mix lengths and include an edge case. Share them with the person and adjust before running.

Run each prompt twice from a clean context: once with the skill, and once as a baseline without it. When improving an existing skill, use the previous version as the baseline. Save the outputs in a workspace folder such as `<skill-name>-workspace/iteration-N/`, one folder per test, named for what it tests.

While the runs finish, write checkable assertions for objective outputs, such as "the output is valid JSON" or "the file contains the three required sections". Do not force assertions onto subjective skills. Record how long each run took and what it cost if the harness reports them.

## 5. Review and improve

Show the person the prompt and the output for each test, side by side with the baseline. If the harness has a browser reviewer, use it. Otherwise present the results in the conversation and ask for feedback inline. Read their comments, and treat an empty comment as approval.

When improving:

- Generalize from the feedback. A fix that only repairs the tested prompts overfits.
- Keep the prompt lean. Remove instructions that the outputs show are not earning their cost.
- If every test run independently wrote the same helper script, bundle that script in `scripts/` and point to it.
- Rerun all tests into a new iteration folder and compare with the previous one. Stop when the person is satisfied, the feedback is empty, or progress stops.

## 6. Optimize the description

Do this after the skill is in good shape.

1. Write about 20 realistic trigger queries: roughly half should trigger the skill, and half should be near misses that share keywords but need something else. Make the near misses hard, not obviously unrelated.
2. Review the list with the person.
3. Run each query a few times, count how often the skill triggers, and rewrite the description to fix the misses without catching the near misses. Hold out a few queries to check that the new description generalizes. The upstream `run_loop.py` automates this when the `claude` command line tool is available.
4. Apply the best description and confirm the validator still passes.

Skills trigger on tasks that are not trivial. A one-step request may never consult a skill, so make test queries complex enough to need one.

## 7. Package or commit

- In this repository, commit the folder to the development branch and run validators through GitHub Actions. Never run validators or tests locally. Promote only after CI passes for the exact commit. Use `context-rich-commits` for the commit message and `deploy-checklist` before promoting.
- To share one skill as a file, zip the folder into a `.skill` file with the upstream `package_skill.py` when it is available. A plain zip of the folder works as well.

## Updating an existing skill

Keep the original name and folder. Copy the skill to a writable location before editing if it is installed read-only. Preserve its behavior and its registration points, and never fix a failing skill by deleting the failing part.

## Report

State the skill created or changed, the tests run and their results, the validator and CI status, and anything not verified.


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


## Mandatory remote validation

All software validators, scanners, installer tests, builds, and test suites
must run through GitHub Actions on dev, never locally. Skill behavior prompts
may be evaluated in clean model contexts, but do not execute project test
commands on the local machine. Watch the exact pushed SHA before promotion.
