#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGETS=(
    "$HOME/.agents/skills"
    "$HOME/.claude/skills"
    "$HOME/.kiro/skills"
)
DRY_RUN=0

if [[ "${1:-}" == "--dry-run" && $# -eq 1 ]]; then
    DRY_RUN=1
elif (($#)); then
    echo "Usage: ./install.sh [--dry-run]" >&2
    exit 2
fi

shopt -s nullglob
SKILL_FILES=("$ROOT_DIR"/*/SKILL.md)

if (("${#SKILL_FILES[@]}" == 0)); then
    echo "No skill directories containing SKILL.md found in $ROOT_DIR" >&2
    exit 1
fi

copied=0
replaced=0

for target in "${TARGETS[@]}"; do
    if ((DRY_RUN)); then
        printf 'Target: %s\n' "$target"
    else
        mkdir -p "$target"
    fi

    for skill_file in "${SKILL_FILES[@]}"; do
        skill_dir="$(dirname "$skill_file")"
        skill_name="$(basename "$skill_dir")"
        destination="$target/$skill_name"

        if ((DRY_RUN)); then
            if [[ -e "$destination" || -L "$destination" ]]; then
                printf 'Would remove existing skill: %s\n' "$destination"
            fi
            printf 'Would copy %s to %s\n' "$skill_dir" "$target/"
            continue
        fi

        if [[ -e "$destination" || -L "$destination" ]]; then
            rm -rf -- "$destination"
            ((replaced += 1))
        fi

        cp -R -- "$skill_dir" "$target/"
        ((copied += 1))
    done
done

printf '\nSkills found: %d\n' "${#SKILL_FILES[@]}"
printf 'Skill copies installed: %d\n' "$copied"
printf 'Existing skill folders replaced: %d\n' "$replaced"
