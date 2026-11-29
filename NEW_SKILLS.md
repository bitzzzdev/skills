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
