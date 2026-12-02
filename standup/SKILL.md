---
name: standup
description: Generates a standup update from recent activity. Use when preparing for daily standup, summarizing yesterday's commits, pull requests, and ticket moves, formatting work into yesterday, today, and blockers, or structuring rough notes into a shareable update.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Standup

Build a short standup update from real activity. Report only work that happened and plans the person confirmed.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `standup`.

## Sources

1. What the person tells you. Structure it and keep their facts.
2. Git history. Run `git log --since=yesterday --author=<name> --oneline` and read recent checkpoint commits and the repository progress file. `context-rich-commits` describes the checkpoint format.
3. Connected tools, when available: pull requests opened, reviewed, and merged, tickets moved to in progress or done, build and deploy status, and chat threads that need a reply.

## Output

```markdown
## Standup: [date]

### Yesterday
- [Completed item, with a ticket or commit reference]

### Today
- [Planned item, with a ticket reference]

### Blockers
- [Blocker, with context and who can help]
```

## Rules

- Do not invent work, tickets, or progress. If the history is empty, say so and ask what to include.
- Keep each line to one outcome. Prefer results over activity, such as "fixed the mixin registration crash" over "looked at the crash".
- Write in first person for the person's own work, matching the repository voice in `human-writing`. Use no emoji.
- Mark a blocker only when something outside the person's control stops the work, and name who can unblock it.
- Offer to reformat for Slack, email, or the team's standup tool.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
