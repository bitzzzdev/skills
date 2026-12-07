#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INSTALL="$ROOT_DIR/install.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

fail() {
    echo "FAIL: $1" >&2
    exit 1
}

shopt -s nullglob
SKILL_FILES=("$ROOT_DIR"/*/SKILL.md)
EXPECTED="${#SKILL_FILES[@]}"
((EXPECTED > 0)) || fail "no skills found"

HOME="$TMP/dry" "$INSTALL" --dry-run > "$TMP/dry.log"
[[ ! -e "$TMP/dry/.agents/skills" ]] || fail "dry run created a directory"
grep -q 'Would copy' "$TMP/dry.log" || fail "dry run did not list copies"

first_skill="$(basename "$(dirname "${SKILL_FILES[0]}")")"
mkdir -p "$TMP/install/.agents/skills/$first_skill"
printf 'stale content\n' > "$TMP/install/.agents/skills/$first_skill/stale-marker"
mkdir -p "$TMP/install/.claude/skills"
ln -s "$TMP/install/missing-skill" "$TMP/install/.claude/skills/$first_skill"
mkdir -p "$TMP/install/.kiro/skills/$first_skill"
printf 'old content\n' > "$TMP/install/.kiro/skills/$first_skill/old-marker"

HOME="$TMP/install" "$INSTALL" > "$TMP/install.log"

for target in "$TMP/install/.agents/skills" "$TMP/install/.claude/skills" "$TMP/install/.kiro/skills"; do
    for skill_file in "${SKILL_FILES[@]}"; do
        skill_dir="$(dirname "$skill_file")"
        skill_name="$(basename "$skill_dir")"
        destination="$target/$skill_name"

        [[ -d "$destination" && ! -L "$destination" ]] || fail "skill was not copied as a directory: $destination"
        [[ -f "$destination/SKILL.md" ]] || fail "SKILL.md missing from $destination"
        cmp -s "$skill_dir/SKILL.md" "$destination/SKILL.md" || fail "SKILL.md differs in $destination"
    done
done

[[ ! -e "$TMP/install/.agents/skills/$first_skill/stale-marker" ]] || fail "stale content was not removed"
[[ ! -e "$TMP/install/.kiro/skills/$first_skill/old-marker" ]] || fail "old content was not removed"

printf 'local edit\n' > "$TMP/install/.agents/skills/$first_skill/local-edit"
HOME="$TMP/install" "$INSTALL" > "$TMP/repeat.log"
[[ ! -e "$TMP/install/.agents/skills/$first_skill/local-edit" ]] || fail "repeat install did not replace the installed copy"
grep -q 'Existing skill folders replaced: ' "$TMP/repeat.log" || fail "repeat install did not report replacements"

mkdir -p "$TMP/dry-conflict/.agents/skills/$first_skill"
printf 'preserve\n' > "$TMP/dry-conflict/.agents/skills/$first_skill/marker"
HOME="$TMP/dry-conflict" "$INSTALL" --dry-run > "$TMP/dry-conflict.log"
[[ -d "$TMP/dry-conflict/.agents/skills/$first_skill" ]] || fail "dry run changed existing directory"
[[ "$(cat "$TMP/dry-conflict/.agents/skills/$first_skill/marker")" == "preserve" ]] || fail "dry run changed existing content"
grep -q 'Would remove existing skill' "$TMP/dry-conflict.log" || fail "dry run did not describe replacement"

echo "all installer tests passed ($EXPECTED skills)"
