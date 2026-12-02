---
name: documentation
description: Writes and maintains technical documentation. Use for "write docs for", "document this", "create a README", "write a runbook", "onboarding guide", API docs, architecture docs, or any technical writing for a project. Always pair with human-writing.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Technical Documentation

Write clear, maintainable technical documentation for different audiences and purposes. Read `human-writing/SKILL.md` first and follow the repository voice and punctuation rules in everything you write.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `documentation`.

## Document types

### README
- What this is and why it exists
- Installation (how to install the package or tool, not build from source)
- Quick start (under 5 minutes to first success)
- Configuration and usage
- Link to dedicated build-from-source documentation (do not put build steps here)
- Contributing guide

### Build-from-source documentation
- What build tools and versions are required
- Step-by-step commands to build from source
- How to verify the build succeeded
- Where to report build failures
- Link back to the README for installation and usage

### API documentation
- Endpoint reference with request and response examples
- Authentication and error codes
- Rate limits and pagination
- SDK examples

### Runbook
- When to use this runbook
- Prerequisites and access needed
- Step-by-step procedure
- Rollback steps
- Escalation path

### Architecture doc
- Context and goals
- High-level design with diagrams
- Key decisions and trade-offs
- Data flow and integration points

### Onboarding guide
- Environment setup
- Key systems and how they connect
- Common tasks with walkthroughs
- Who to ask for what

### Decision record (ADR)
- Use `architecture` for the format, numbering, and status rules
- Keep superseded records and link them to the new one

### Postmortem and incident update
- Use `incident-response` for the severity table, update format, and blameless postmortem
- Every action item has an owner and a date

### Test plan
- Use `testing-strategy` for what to test, the test type for each area, and coverage gaps

### Deploy checklist and release notes
- Use `deploy-checklist` before a deploy or promotion, and keep the changelog matching what ships

### Tech debt report
- Use `tech-debt` for the categories, the scoring formula, and the phased plan

### Standup and progress update
- Use `standup` for yesterday, today, and blockers drawn from real activity

## Principles

1. Write for the reader. Decide who is reading this and what they need.
2. Start with the most useful information. Do not bury the lede.
3. Show, do not tell. Use code examples, commands, and screenshots.
4. Keep it current. Outdated docs are worse than no docs.
5. Link, do not duplicate. Reference other docs instead of copying them.
6. Document real behavior only. Run or read the code before describing a command, flag, endpoint, or limit. Never invent support channels, legal facts, or known issues.
7. Keep the README free of build-from-source steps. The README explains what the project is and how to install and use it. Build-from-source instructions belong in dedicated documentation (such as `docs/build-from-source.md` or `BUILD.md`), and the README only links to them.
8. When documenting a release, also apply `production-ready` for the required public documents.
9. When a skill is added or its behavior changes, follow `skill-creator`, then update the README catalog, the changelog, `skill-router`, and `skill-recall`.
