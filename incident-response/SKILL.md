---
name: incident-response
description: Runs an incident response workflow covering triage, communication, mitigation, and a blameless postmortem. Use for "we have an incident", "production is down", an alert that needs a severity assessment, a status update during an incident, or a postmortem after resolution.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Incident Response

Manage an incident from detection through postmortem. Start writing immediately and update as you learn more.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `incident-response`.

## Modes

- New: start an incident from a description or alert.
- Update: post a status update.
- Postmortem: build a postmortem from the recorded timeline.

If the phase is unclear, ask which phase the incident is in.

## Phases

1. Triage. Assess severity, identify affected systems and users, and assign roles: incident commander, communications, and responders.
2. Communicate. Draft the internal update, draft customer communication when needed, and set the cadence.
3. Mitigate. Record each action with its time, track the timeline, and confirm resolution with evidence.
4. Postmortem. Write the blameless document, rebuild the timeline, find the root cause with five whys, and assign action items with owners.

## Severity

| Level | Criteria | Response |
|---|---|---|
| SEV1 | Service down, all users affected | Immediate, all hands |
| SEV2 | Major feature degraded, many users affected | Within 15 minutes |
| SEV3 | Minor feature issue, some users affected | Within 1 hour |
| SEV4 | Cosmetic or low-impact issue | Next business day |

## Status update format

```markdown
## Incident update: [title]
**Severity:** SEV[1-4] | **Status:** Investigating | Identified | Monitoring | Resolved
**Impact:** [who or what is affected]
**Last updated:** [timestamp]

### Current status
[What is known now]

### Actions taken
- [Action]

### Next steps
- [What happens next, and the time of the next update]

### Timeline
| Time | Event |
|---|---|
| [HH:MM] | [Event] |
```

## Postmortem format

```markdown
## Postmortem: [incident title]
**Date:** [date] | **Duration:** [hours] | **Severity:** SEV[X]
**Authors:** [names] | **Status:** Draft

### Summary
[Two or three plain sentences]

### Impact
- [Users affected]
- [Duration]
- [Business impact, if it can be measured]

### Timeline
| Time (UTC) | Event |
|---|---|
| [HH:MM] | [Event] |

### Root cause
[What caused the incident, with evidence]

### Five whys
1. Why did [symptom] happen? Because [cause].
2. Why did [cause 1] happen? Because [cause].
3. Why did [cause 2] happen? Because [cause].
4. Why did [cause 3] happen? Because [cause].
5. Why did [cause 4] happen? [Root cause]

### What went well
- [Item]

### What went poorly
- [Item]

### Action items
| Action | Owner | Priority | Due |
|---|---|---|---|
| [Action] | [Person] | P0, P1, or P2 | [Date] |

### Lessons learned
[Key takeaways]
```

## Rules

- Keep updates factual: what is known, what has been done, what is next, and when the next update arrives. No speculation. Mark unknowns as unknown.
- Postmortems are blameless. Describe systems and processes, not individuals.
- Find the root cause with `debug` and `debug-and-fix`, and check upstream trackers with `issue-research` when a dependency may be at fault. A mitigation such as a rollback is not a root-cause fix. Record both.
- Do not take a destructive or irreversible mitigation, such as deleting data, force-pushing, or changing production settings, without the owner's explicit approval.
- If a credential may have leaked, follow `credential-safety`: treat it as compromised and rotate it.
- Every action item needs an owner and a date, and a follow-up regression test or guard where one applies. Use `testing-strategy` for the test.
- Write postmortems with `documentation` and `human-writing`. When connectors for monitoring, paging, or chat are available, pull alert details and post updates to the incident channel.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
