# Upstream source

This skill is adapted from the `skill-creator` example skill published by Anthropic.

- License: Apache License 2.0. The full text is in `LICENSE.txt` in this folder.
- Copied: the workflow of capturing intent, interviewing, writing, testing with and without the skill, reviewing, improving, and optimizing the description.
- Not copied: the upstream `scripts/`, `agents/`, `eval-viewer/`, `assets/`, and `references/schemas.md`. They depend on the Claude tooling, so use them from the upstream skill when the active harness provides it.
- Local changes: this repository's update check, writing rules, validator rules, catalog and changelog steps, router and recall steps, and the commit and promotion flow.
