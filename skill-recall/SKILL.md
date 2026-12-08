---
name: skill-recall
description: Keeps the selected skills in force for the whole session by saving the skill-router decision to a state file and re-reading it at checkpoints, with an optional background timer or watcher subagent that flags when a reminder is due. Use in every long, multi-step, or multi-agent session, after context compaction or resume, and whenever the user says remind, remember the skills, or stay on the skills. Runs automatically after skill-router.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Skill Recall

Agents drift. Early in a session they follow the selected skills, then a long tool loop, a context compaction, or a hand-off to another agent pushes the rules out of attention. This skill keeps the decision from skill-router alive for the whole session.

A background timer or subagent cannot interrupt a running agent. What it can do is make a reminder available, and the agent must pick it up at a checkpoint. Design every mechanism below around that fact, and never claim a reminder was delivered unless you saw it arrive.

## 1. Save the decision

Right after skill-router picks skills, write a short state file outside the repository so it is never committed:

- Path: `${TMPDIR:-/tmp}/skill-recall/<project>-<session>.md`. Create the folder first.
- Contents, kept under 40 lines: the date and time, the task in one line, the always-on skills, each USE skill with one reason, the non-negotiable rules, and the paths of the SKILL.md files to re-read.
- Non-negotiable rules to copy in: fix the root cause and never delete the broken feature, file, registration, route, or test to silence an error; read error-docs-lookup before fixing a failed command; no dashes or emoji in written text; run credential-safety before commit or push; walk deploy-checklist before any promotion; add a regression test with every defect fix.
- Store no secrets, tokens, or private data in it.

Update the file whenever skill-router re-runs because scope changed.

## 2. Checkpoint rule (always works)

Re-read the state file, and the SKILL.md of any skill you are about to rely on, at each of these points:

- Before starting each new phase of the plan
- After about every ten tool calls in one stretch of work
- After any failed command, test, or build
- Before writing or editing documentation, a commit message, or a handoff
- Before committing, pushing, or declaring the work done
- Before promoting a branch to production: re-read deploy-checklist and confirm every item has evidence for the exact commit
- After a context compaction, a resume, or a model or harness switch
- Whenever the `due` marker described below exists

After re-reading, state in one line which skills are in force and carry on. If a skill was missed earlier, repair the work now instead of continuing.

## 3. Background timer (optional, where the harness can run background shell jobs)

A timer drops a `due` marker so the agent knows a reminder is overdue. Start it once per session, record its PID, and stop it when the task ends. Keep the interval at five minutes or longer so it does not become noise.

Bash:

```bash
d="${TMPDIR:-/tmp}/skill-recall"; mkdir -p "$d"; f="$d/<project>-<session>"
( while [ -f "$f.run" ]; do sleep 300; : > "$f.due"; done ) >/dev/null 2>&1 &
echo $! > "$f.pid"; : > "$f.run"
```

Fish:

```fish
set d (set -q TMPDIR; and echo $TMPDIR; or echo /tmp)/skill-recall; mkdir -p $d; set f $d/<project>-<session>
fish -c 'while test -f '$f'.run; sleep 300; touch '$f'.due; end' >/dev/null 2>&1 &
echo $last_pid > $f.pid; touch $f.run
```

At a checkpoint, if `<f>.due` exists, re-read the state file and delete the marker. At task end, delete `<f>.run` and the pid file, and confirm the loop has exited. Local scheduling tools that only live inside the session vanish when it ends, so treat them as session-scoped helpers.

## 4. Watcher subagent (optional, where subagents or messaging exist)

When the harness lets a subagent message the main agent, start one background watcher with this contract:

- Goal: every few minutes, read the state file and the shared progress or handoff file, and compare them with what the main agent reports it is doing.
- Output: send the main agent one short message listing the skills in force and any skill that looks missed. Send nothing when the work is on track.
- Limits: read-only, no edits, no commits, no settings changes, stop when told the task is finished.

If messages are only delivered when the main agent is idle, say so in the report and rely on the checkpoint rule. The watcher is a helper, not the guarantee.

## 5. Multi-agent work

When delegating with parallel-agent-orchestration or bento-terminal-orchestration, put the state file path and the always-on skills into every worker's task contract. Each worker applies the checkpoint rule on its own. The coordinator re-reads the state file before integrating results and before verification.

## 6. Harness hooks (only if the user asks)

Some hosts run a command on each user prompt or after each tool call and add its output to the agent's context. Offering a hook that prints the state file is acceptable. Do not edit the user's agent settings or hook configuration without an explicit request, because this repository never changes agent settings on its own. Check the current hook documentation for the active host before suggesting syntax.

## Report

For long work, report where the state file lives, which mechanisms are running, and any reminder you noticed and acted on. At the end, report that the timer and watcher were stopped.


## Mandatory shared rule refresh

At the start of every substantive task, synchronize the shared skills
repository's latest dev branch. At each phase checkpoint, check whether a
newer dev commit exists. If it does, refresh the affected skills, rerun
skill-router, and update the state file before continuing. Preserve local
changes and report any synchronization blocker.


## Immediate user instruction updates

A new explicit user instruction becomes active as soon as it is received,
including when it changes the scope or supersedes an earlier rule during an
ongoing session. At the next turn or tool-action boundary, stop the stale
plan, turn the new requirement into an acceptance criterion, re-read the
affected instructions and complete relevant skills, rerun skill-router when
scope changes, and update this state file before continuing.

Repeat the refresh after compaction, resume, model or harness switch, before
each implementation phase, before commits and pushes, and before reporting
completion. Do not ask the user to repeat an instruction already given.
Do not assume every host hot-reloads instructions during a running request.
Use the host-specific mechanism and never claim a reload unless confirmed.

## Development push and CI checkpoints

Routine pushes and CI repairs on the configured development branch are
pre-authorized. Do not ask for confirmation. After every push, use ci-watch
for the exact SHA. For every failure, read error-docs-lookup, search the web
for the exact error, open official versioned documentation, fix the root
cause, add regression coverage, and push the repair.
