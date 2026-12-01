---
name: workspace-rules
description: >
  Guides an agent to create, read, and commit a workspace-specific rules file
  named RULES.md at the repository root. Use it when recording conventions,
  decisions, or constraints that apply to one workspace, when reading those
  rules before starting work, or when saving and pushing the rules file to
  git. Near misses: game rules, firewall rules, or a general git push with no
  rules file.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Workspace Rules

This skill manages a single workspace rules file, `RULES.md`, kept at the
repository root. It holds the conventions, decisions, and constraints that
apply to this workspace and to any agent working here. The skill has three
steps: read the rules, save the rules, and push the rules.

A rules file matters because a new agent has no memory of earlier sessions.
Without RULES.md, each session re-discovers the same conventions. With it, the
agent reads the rules first and works consistently across sessions.

## 1. Read the rules

Before making any change in the workspace, check for `RULES.md` at the
repository root.

- If `RULES.md` exists, read it in full before editing, committing, or pushing.
- Apply the rules it contains: code style, commit conventions, test
  requirements, branch rules, and anything else it names.
- If `RULES.md` does not exist, proceed without it, but consider creating it
  when you record the first workspace decision.

Command to read it:

```
cat RULES.md
```

or open `RULES.md` directly.

## 2. Save the rules

When a session produces a decision, convention, or constraint that should
apply to this workspace, add it to `RULES.md`. Create the file if it does not
exist.

### Detect rule-sounding language

Treat any user statement as a candidate rule when it uses rule-sounding words
such as:

- should, must, shall
- always, never
- require, required
- rule, convention, standard, policy, guideline
- only, never, forbid, prohibit

Examples of rule-sounding statements:

- "You should run tests before every commit."
- "Commits must go to dev first."
- "Never push secrets to this repo."
- "This workspace requires pytest for all new code."

When you hear these words, treat the point as a rule and save it to
`RULES.md` in the same session, before committing the work it describes.

Keep `RULES.md` short and focused. Each entry should state the rule, where it
applies, and why it exists. Avoid restating code or repeating general advice.

Suggested format:

```
# Workspace rules

## Code style
- ...

## Commit conventions
- ...

## Tests
- ...

## Branch and push
- ...
```

One rule per line where possible. Name files, commands, and paths exactly.
Update `RULES.md` before committing the work it describes, so the rules and
the change travel together.

## 3. Push the rules

After saving `RULES.md`, commit and push it like any other workspace change.

1. Check the working tree: `git status --short`
2. Stage the file: `git add RULES.md`
3. Commit it: `git commit -m "Save workspace rules in RULES.md"`
4. Push it: `git push`

Push to the `dev` branch first unless the workspace uses a different default.
Only push to a production branch when the user explicitly authorizes it and any
required CI passes for the exact commit.

## Output template

When the user asks to read the rules, output the full contents of `RULES.md`
or say "No RULES.md found at the workspace root."

When the user asks to save the rules, output the sections added or changed,
then confirm the file path.

When the user asks to push the rules, output the commit SHA and the push
result.

## Examples

Read the rules before starting:

- "What are the rules for this workspace?"
- "Read RULES.md before you edit anything."

Save a decision:

- "Record that this workspace runs tests with pytest and commits to dev first."

Save a rule from rule-sounding language:

- "You should run tests before every commit."  -> add a Tests rule to RULES.md
- "Commits must go to dev first."              -> add a Branch and push rule to RULES.md
- "Never push secrets to this repo."           -> add a Safety rule to RULES.md

Push the rules:

- "Save the workspace rules to RULES.md and push them."

## Safety

Never put secrets, tokens, passwords, or private data in `RULES.md`. Commit
messages are permanent and public in most repositories. Apply
`credential-safety` before committing or pushing.

## Registration

This skill is conditional. Add it to skill-router when creating or changing
workspace rules. It is not part of the always-on baseline.
