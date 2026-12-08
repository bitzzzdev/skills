# Shared AI Agent Skills

A collection of reusable skills, references, and scripts for coding agents.

GitHub bitzzzdev/skills, branch dev, is the source of truth. GitLab bitzzdev/skills is a mirror.

## Install shared skills

    git clone --branch dev https://github.com/bitzzzdev/skills.git
    cd skills
    ./install.sh

The installer copies every top-level directory containing a SKILL.md into the shared, Claude Code, and Kiro skill directories. Each run removes the existing installed copy of each repository skill and copies the current version again. Unrelated skills are left untouched. Local edits inside managed skill folders are overwritten. Use ./install.sh --dry-run to preview.

## Install project instructions

Run this from the skills repository to add shared agent instructions to another project:

    ./install.sh --workspace /path/to/project

Omit the path to use the current working directory:

    ./install.sh --workspace

This installs AGENTS.md for Codex and OpenCode, CLAUDE.md for Claude Code, GEMINI.md for Gemini CLI, .github/copilot-instructions.md for GitHub Copilot, .cursor/rules/shared-skills.mdc for Cursor, and .kiro/steering/shared-skills.md for Kiro.

Missing files are created. Existing files are preserved and receive the shared section. Later runs replace only the section between the shared-skills markers, leaving project-specific text outside it untouched. Destination symlinks are rejected. Preview with:

    ./install.sh --workspace /path/to/project --dry-run

Install or refresh both user-level skills and workspace instructions:

    ./install.sh --all /path/to/project

The workspace files tell agents to load shared skills and read selected skills in full. They cannot guarantee compliance if an agent ignores project instructions. Check the active agent's loaded-instructions view or context to confirm discovery.

## Task routing

Every substantive task starts with agent-self-awareness and skill-router. The router inventories all available skills and tags each USE or SKIP with a task-specific reason. Read the complete SKILL.md and mandatory references for every selected skill. The complete inventory is maintained in skill-router/SKILL.md.

## Repository workflow

- Work on dev or a feature branch.
- Read the current checkpoint and Git history before editing.
- Preserve unrelated work and existing behavior.
- Use current official documentation for unfamiliar APIs and errors.
- Push changes to dev and monitor GitHub Actions for the exact pushed SHA.
- Promote only the exact verified commit after the user authorizes the production target.

## Validation

GitHub Actions validates skill frontmatter, Python tools, writing scanner tests, changed-file checks, shell syntax, installer behavior, workspace instruction merging, and skill synchronization on Python 3.12 and 3.15.

## License

See LICENSE.
