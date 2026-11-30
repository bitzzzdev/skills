---
name: code-review
description: Reviews code changes for security, performance, correctness, and preserved behavior. Use for a PR URL or diff, "review this before I merge", "is this code safe?", or checking a change for N+1 queries, injection risks, missing edge cases, error handling gaps, or deleted features. Pair with credential-safety before merging.
---

## Check for skill folder updates

Before applying this skill, identify its installed directory. Run
`git status --short --branch` from that directory, or run
`git -C <skill-folder> status --short --branch` from elsewhere. When network
access is available, run `git -C <skill-folder> fetch --dry-run`. Pull
available updates before proceeding. If the skill is not installed from a Git
repository, use the current installed files and report that no upstream check
was available.

# Code Review

Review code changes with a structured lens on security, performance, correctness, and maintainability.

Adapted from the Anthropic engineering plugin (version 1.2.0), skill `code-review`.

## Usage

Review the provided PR URL, diff, or file path. If none is provided, ask what to review. The skill works standalone: paste a diff or point to files. With source control connected, pull the PR diff and CI status automatically. With a project tracker, link findings to tickets and check the change meets the stated requirements. With a knowledge base, check against team coding standards.

## Review dimensions

### Security
- SQL injection, XSS, CSRF
- Authentication and authorization flaws
- Secrets or credentials in code (also apply `credential-safety`)
- Insecure deserialization
- Path traversal
- SSRF

### Performance
- N+1 queries
- Unnecessary memory allocations
- Algorithmic complexity, such as quadratic work in hot paths
- Missing database indexes
- Unbounded queries or loops
- Resource leaks

### Correctness
- Edge cases such as empty input, null, and overflow
- Race conditions and concurrency issues
- Error handling and propagation
- Off-by-one errors
- Type safety

### Preserved behavior
- Flag any deleted file, class, route, module, dependency, or test, and check every static, dynamic, and configuration reference to it, including registries, mixin configs, manifests, and reflection.
- Treat a removal that makes a build or test pass as a critical issue unless the author states the removal was intended and the evidence supports it.
- Confirm that a fix repairs the root cause instead of bypassing the failing path, and that it has a regression test.

### Maintainability
- Naming clarity
- Single responsibility
- Duplication
- Test coverage
- Documentation for non-obvious logic

## Output

```markdown
## Code Review: [PR title or file]

### Summary
[1-2 sentence overview of the changes and overall quality]

### Critical Issues
| # | File | Line | Issue | Severity |
|---|------|------|-------|----------|
| 1 | [file] | [line] | [description] | Critical |

### Suggestions
| # | File | Line | Suggestion | Category |
|---|------|------|------------|----------|
| 1 | [file] | [line] | [description] | Performance |

### What Looks Good
- [Positive observations]

### Verdict
[Approve / Request Changes / Needs Discussion]
```

## Related skills

- Missing or weak tests: use `testing-strategy` to plan the coverage and the regression test.
- Repeated maintainability problems: record and rank them with `tech-debt`.
- Before merging to a production branch: walk `deploy-checklist` for the exact commit.

## Tips

1. Provide context such as "this is a hot path" or "this handles PII".
2. Specify concerns such as "focus on security" to narrow the review.
3. Include tests so coverage and quality are checked too.
