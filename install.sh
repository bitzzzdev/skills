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

backup_path() {
    local path="$1"
    local backup="${path}.backup.$(date '+%Y%m%d-%H%M%S')"
    local suffix=1

    while [[ -e "$backup" || -L "$backup" ]]; do
        backup="${path}.backup.$(date '+%Y%m%d-%H%M%S').$suffix"
        ((suffix += 1))
    done

    printf '%s\n' "$backup"
}

shopt -s nullglob
SKILL_FILES=("$ROOT_DIR"/*/SKILL.md)

if (("${#SKILL_FILES[@]}" == 0)); then
    echo "No skill directories containing SKILL.md found in $ROOT_DIR" >&2
    exit 1
fi

created=0
unchanged=0
backed_up=0

for target in "${TARGETS[@]}"; do
    if ((DRY_RUN)); then
        echo "Target: $target"
    else
        mkdir -p "$target"
    fi

    for skill_file in "${SKILL_FILES[@]}"; do
        skill_dir="$(dirname "$skill_file")"
        link="$target/$(basename "$skill_dir")"

        if [[ -L "$link" && "$link" -ef "$skill_dir" ]]; then
            ((unchanged += 1))
            continue
        fi

        if [[ -e "$link" || -L "$link" ]]; then
            backup="$(backup_path "$link")"
            if ((DRY_RUN)); then
                printf 'Would back up %s to %s\n' "$link" "$backup"
            else
                mv -- "$link" "$backup"
                printf 'Backed up %s to %s\n' "$link" "$backup"
                ((backed_up += 1))
            fi
        fi

        if ((DRY_RUN)); then
            printf 'Would link %s to %s\n' "$link" "$skill_dir"
        else
            ln -s "$skill_dir" "$link"
            ((created += 1))
        fi
    done
done

printf '\nSkills found: %d\n' "${#SKILL_FILES[@]}"
printf 'Links created: %d\n' "$created"
printf 'Links already correct: %d\n' "$unchanged"
printf 'Existing paths backed up: %d\n' "$backed_up"
