---
name: architecture
description: Creates or evaluates an architecture decision record (ADR). Use when choosing between technologies such as Kafka or SQS, documenting a design decision with trade-offs and consequences, reviewing a system design proposal, or designing a new component from requirements and constraints. Use system-design for the full design, and this skill to record the decision.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Architecture Decision Records

Create an Architecture Decision Record (ADR) or evaluate a proposed design. Ground every option in the existing codebase and constraints before comparing anything.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `architecture`.

## Modes

- Create an ADR: "Should we use Kafka or SQS for the event bus?"
- Evaluate a design: "Review this microservices proposal."
- System design: "Design the notification system." Use `system-design` for requirements gathering, scalability analysis, and trade-off evaluation, then record the outcome here.

## Process

1. Read the repository first. Find existing ADRs (commonly `docs/adr/`, `docs/decisions/`, or `adr/`) and reuse their numbering, template, and status vocabulary.
2. State the constraints up front: deadline, load, budget, team skills, compliance, and the current stack.
3. Name at least two real options, including "keep the current approach". Do not invent a weak option only to make another one win.
4. Check current, version-specific documentation for every technology under comparison. Use `error-docs-lookup` and `deep-research` when the facts are not in the repository.
5. Compare on explicit dimensions, then write the trade-offs in plain language.
6. Record what becomes easier, what becomes harder, and what to revisit, with a trigger for the revisit such as a traffic level or a dependency end of life.

## ADR format

```markdown
# ADR-[number]: [Title]

**Status:** Proposed | Accepted | Deprecated | Superseded
**Date:** [Date]
**Deciders:** [Who signs off]

## Context
[The situation and the forces at play]

## Decision
[The change being proposed or adopted]

## Options considered

### Option A: [Name]
| Dimension | Assessment |
|---|---|
| Complexity | [Low, medium, high, with the reason] |
| Cost | [Assessment] |
| Scalability | [Assessment] |
| Team familiarity | [Assessment] |

**Pros:** [List]
**Cons:** [List]

### Option B: [Name]
[Same format]

## Trade-off analysis
[The key trade-offs and the reasoning]

## Consequences
- [What becomes easier]
- [What becomes harder]
- [What to revisit, and the trigger]

## Action items
1. [ ] [Implementation step]
2. [ ] [Follow-up]
```

## Rules

- Mark an ADR Proposed until the person who owns the decision accepts it. Never mark it Accepted on your own.
- Keep the old ADR when a decision changes. Mark it Superseded and link the new one.
- Reuse the project's established architecture before proposing a new pattern. Do not drop a stated requirement to make a design look simpler.
- Document real facts only. Do not invent benchmarks, prices, limits, or team preferences.
- Write the record with `documentation` and `human-writing`. When connectors for a knowledge base or project tracker are available, search prior ADRs and link the related tickets.

## Tips

1. State constraints early. "Ship in two weeks" or "handle 10,000 requests per second" changes the answer.
2. Name the options even when you lean one way, so the comparison stays balanced.
3. Include non-functional requirements such as latency, cost, and maintenance burden.

## Skill loop

Before reporting completion, run `skill-router` to confirm this task's skill set is still correct. Read any newly relevant skill's `SKILL.md` and re-check the USE/SKIP decision. This keeps the skill loop closed so no relevant skill is forgotten.
