#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd -P "$(dirname "$0")/.." && pwd)"
INSTALL="$ROOT_DIR/install.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
fail() { echo "FAIL: $1" >&2; exit 1; }
shopt -s nullglob

# A skill is personal when its SKILL.md frontmatter declares personal: true.
# The installer must never hardcode personal skills, so the test detects them
# the same way the installer does.
is_personal_skill() {
  python3 - "$1" <<'PYEOF'
import sys
from pathlib import Path
text = Path(sys.argv[1]).read_text(encoding="utf-8")
if not text.startswith("---\n"):
    sys.exit(1)
parts = text.split("---", 2)
if len(parts) < 3:
    sys.exit(1)
for line in parts[1].splitlines():
    stripped = line.strip()
    if stripped == "personal: true" or stripped.startswith("personal: true "):
        sys.exit(0)
sys.exit(1)
PYEOF
}

all_skills=()
personal_skills=()
standard_skills=()
for skill_file in "$ROOT_DIR"/*/SKILL.md; do
  [[ -f "$skill_file" ]] || continue
  skill_dir="$(dirname "$skill_file")"
  skill_name="$(basename "$skill_dir")"
  all_skills+=("$skill_name")
  if is_personal_skill "$skill_file"; then
    personal_skills+=("$skill_name")
  else
    standard_skills+=("$skill_name")
  fi
done
(( ${#all_skills[@]} > 0 )) || fail "no skills found"

HOME="$TMP/dry" "$INSTALL" --dry-run > "$TMP/dry.log"
[[ ! -e "$TMP/dry/.agents/skills" ]] || fail "dry run created a directory"
grep -q 'Would copy' "$TMP/dry.log" || fail "dry run did not list copies"
# Default dry run must not list personal skills.
for name in "${personal_skills[@]}"; do
  ! grep -Eq "Would copy .*/${name}" "$TMP/dry.log" || fail "dry run listed personal skill: $name"
done
[[ ! -e "$TMP/install/.agents/skills/$first_skill/stale-marker" ]] || fail "stale content was not removed"
[[ ! -e "$TMP/install/.kiro/skills/$first_skill/old-marker" ]] || fail "old content was not removed"
printf 'local edit\n' > "$TMP/install/.agents/skills/$first_skill/local-edit"
HOME="$TMP/install" "$INSTALL" > "$TMP/repeat.log"
[[ ! -e "$TMP/install/.agents/skills/$first_skill/local-edit" ]] || fail "repeat install did not replace the installed copy"
grep -q 'Existing skill folders replaced: ' "$TMP/repeat.log" || fail "repeat install did not report replacements"

first_skill=""
for skill_file in "$ROOT_DIR"/*/SKILL.md; do first_skill="$(basename "$(dirname "$skill_file")")"; break; done
mkdir -p "$TMP/install/.agents/skills/$first_skill"
printf 'stale content\n' > "$TMP/install/.agents/skills/$first_skill/stale-marker"
mkdir -p "$TMP/install/.claude/skills"
ln -s "$TMP/install/missing-skill" "$TMP/install/.claude/skills/$first_skill"
mkdir -p "$TMP/install/.kiro/skills/$first_skill"
printf 'old content\n' > "$TMP/install/.kiro/skills/$first_skill/old-marker"
HOME="$TMP/install" "$INSTALL" > "$TMP/install.log"
for target in "$TMP/install/.agents/skills" "$TMP/install/.claude/skills" "$TMP/install/.kiro/skills"; do
  for name in "${standard_skills[@]}"; do
    destination="$target/$name"
    [[ -d "$destination" && ! -L "$destination" ]] || fail "standard skill was not copied as a directory: $destination"
    [[ -f "$destination/SKILL.md" ]] || fail "SKILL.md missing from $destination"
    cmp -s "$ROOT_DIR/$name/SKILL.md" "$destination/SKILL.md" || fail "SKILL.md differs in $destination"
  done
  for name in "${personal_skills[@]}"; do
    destination="$target/$name"
    [[ ! -e "$destination" && ! -L "$destination" ]] || fail "personal skill was copied without --personal: $destination"
  done
done
[[ ! -e "$TMP/install/.agents/skills/$first_skill/stale-marker" ]] || fail "stale content was not removed"
[[ ! -e "$TMP/install/.kiro/skills/$first_skill/old-marker" ]] || fail "old content was not removed"
printf 'local edit\n' > "$TMP/install/.agents/skills/$first_skill/local-edit"
HOME="$TMP/install" "$INSTALL" > "$TMP/repeat.log"
[[ ! -e "$TMP/install/.agents/skills/$first_skill/local-edit" ]] || fail "repeat install did not replace the installed copy"
grep -q 'Existing skill folders replaced: ' "$TMP/repeat.log" || fail "repeat install did not report replacements"

# --personal installs personal skills too, alongside standard skills.
HOME="$TMP/personal" "$INSTALL" --personal > "$TMP/personal.log"
for target in "$TMP/personal/.agents/skills" "$TMP/personal/.claude/skills" "$TMP/personal/.kiro/skills"; do
  for name in "${standard_skills[@]}"; do
    destination="$target/$name"
    [[ -d "$destination" && ! -L "$destination" ]] || fail "standard skill was not copied with --personal: $destination"
    [[ -f "$destination/SKILL.md" ]] || fail "SKILL.md missing from $destination"
  done
  for name in "${personal_skills[@]}"; do
    destination="$target/$name"
    [[ -d "$destination" && ! -L "$destination" ]] || fail "personal skill was not copied with --personal: $destination"
    [[ -f "$destination/SKILL.md" ]] || fail "SKILL.md missing from $destination"
    cmp -s "$ROOT_DIR/$name/SKILL.md" "$destination/SKILL.md" || fail "SKILL.md differs with --personal: $destination"
  done
done

workspace="$TMP/workspace"
workspace_home="$TMP/workspace-home"
XDG_CONFIG_HOME="$workspace_home/.config" HOME="$workspace_home" "$INSTALL" --workspace "$workspace" > "$TMP/workspace.log"
for path in AGENTS.md OPENCODE.md CODEX.md COPILOT.md CURSOR.md CLAUDE.md GEMINI.md KIRO.md .github/copilot-instructions.md .cursor/rules/shared-skills.mdc .kiro/steering/shared-skills.md; do
  [[ -f "$workspace/$path" ]] || fail "workspace instruction missing: $path"
done
registry="$workspace_home/.config/agent-skills/workspaces.json"
[[ -f "$registry" ]] || fail "workspace registry was not created"
grep -Fq "$workspace" "$registry" || fail "workspace was not registered"
printf 'project-specific rule\n' >> "$workspace/AGENTS.md"
sed -i 's/This file is the workspace-wide bootstrap/DO NOT KEEP THIS STALE TEXT/' "$workspace/AGENTS.md"
XDG_CONFIG_HOME="$workspace_home/.config" HOME="$workspace_home" "$INSTALL" > "$TMP/auto-refresh.log"
grep -q 'project-specific rule' "$workspace/AGENTS.md" || fail "automatic refresh removed project-specific text"
! grep -q 'DO NOT KEEP THIS STALE TEXT' "$workspace/AGENTS.md" || fail "plain installer run did not refresh registered workspace"
grep -q 'refreshing workspace:' "$TMP/auto-refresh.log" || fail "plain installer did not refresh registered workspaces"

workspace2="$TMP/workspace-two"
XDG_CONFIG_HOME="$workspace_home/.config" HOME="$workspace_home" "$INSTALL" --workspace "$workspace2" > "$TMP/workspace-two.log"
XDG_CONFIG_HOME="$workspace_home/.config" HOME="$workspace_home" "$INSTALL" --list-workspaces > "$TMP/workspaces.log"
grep -Fq "$workspace" "$TMP/workspaces.log" || fail "first workspace missing from list"
grep -Fq "$workspace2" "$TMP/workspaces.log" || fail "second workspace missing from list"
XDG_CONFIG_HOME="$workspace_home/.config" HOME="$workspace_home" "$INSTALL" --forget-workspace "$workspace2" > "$TMP/forget.log"
XDG_CONFIG_HOME="$workspace_home/.config" HOME="$workspace_home" "$INSTALL" --list-workspaces > "$TMP/workspaces-after-forget.log"
! grep -Fq "$workspace2" "$TMP/workspaces-after-forget.log" || fail "forgotten workspace remains registered"

dry_workspace="$TMP/workspace-dry"
dry_home="$TMP/workspace-dry-home"
XDG_CONFIG_HOME="$dry_home/.config" HOME="$dry_home" "$INSTALL" --workspace "$dry_workspace" --dry-run > "$TMP/workspace-dry.log"
[[ ! -e "$dry_workspace" ]] || fail "workspace dry run created files"
[[ ! -e "$dry_home/.config/agent-skills/workspaces.json" ]] || fail "workspace dry run changed registry"
grep -q 'would-register:' "$TMP/workspace-dry.log" || fail "workspace dry run did not preview registration"
grep -q 'refreshing workspace:' "$TMP/workspace-dry.log" || fail "workspace dry run did not preview the registered workspace"
opencode_home="$TMP/opencode-home"
opencode_config="$TMP/opencode-config"
XDG_CONFIG_HOME="$opencode_config" HOME="$opencode_home" "$INSTALL" --opencode-plugin > "$TMP/opencode-plugin.log"
plugin_target="$opencode_config/opencode/plugins/agent-skills-sync"
[[ -f "$plugin_target/package.json" ]] || fail "OpenCode plugin package was not installed"
[[ -f "$plugin_target/src/index.ts" ]] || fail "OpenCode plugin entry point was not installed"
[[ -f "$plugin_target/.agent-skills-installer-managed" ]] || fail "OpenCode plugin ownership marker is missing"
[[ "$(cat "$plugin_target/.agent-skills-repo")" == "$ROOT_DIR" ]] || fail "OpenCode plugin repository path is incorrect"
grep -q 'Installed OpenCode plugin:' "$TMP/opencode-plugin.log" || fail "installer did not report OpenCode plugin installation"

dry_opencode_home="$TMP/opencode-dry-home"
dry_opencode_config="$TMP/opencode-dry-config"
XDG_CONFIG_HOME="$dry_opencode_config" HOME="$dry_opencode_home" "$INSTALL" --dry-run --opencode-plugin > "$TMP/opencode-plugin-dry.log"
[[ ! -e "$dry_opencode_config/opencode/plugins/agent-skills-sync" ]] || fail "OpenCode plugin dry run created files"
grep -q 'Would install OpenCode plugin:' "$TMP/opencode-plugin-dry.log" || fail "OpenCode plugin dry run did not preview installation"

# Invalid argument handling.
! "$INSTALL" --bogus > "$TMP/invalid.log" 2>&1 || fail "invalid argument was accepted"
grep -q 'Usage:' "$TMP/invalid.log" || fail "invalid argument did not show usage"


hook_home="$TMP/prompt-home"
hook_workspace="$TMP/prompt-project"
hook_codex="$hook_home/codex config"
hook_claude="$hook_home/claude config"
mkdir -p "$hook_codex" "$hook_claude"
printf '%s\n' '{"hooks":{"UserPromptSubmit":[{"hooks":[{"type":"command","command":"existing-hook"}]}]}}' > "$hook_codex/hooks.json"
printf '%s\n' '{"keepSetting":true}' > "$hook_claude/settings.json"
hook_env=(env "HOME=$hook_home" "CODEX_HOME=$hook_codex" "CLAUDE_CONFIG_DIR=$hook_claude")
"${hook_env[@]}" "$INSTALL" --workspace "$hook_workspace" --prompt-hooks --dry-run > "$TMP/prompt-dry.log"
grep -q 'Would install prompt hook' "$TMP/prompt-dry.log" || fail "prompt hook dry run did not report installation"
[[ ! -e "$hook_workspace" ]] || fail "prompt hook dry run registered workspace"
for _ in 1 2; do
  "${hook_env[@]}" "$INSTALL" --workspace "$hook_workspace" --prompt-hooks > "$TMP/prompt.log"
done
grep -q 'Cloud tools and CI' "$hook_workspace/CLAUDE.md" || fail "Claude Code provider rules missing"
grep -q 'load_task_context' "$hook_workspace/CODEX.md" || fail "Codex MCP routing rules missing"
[[ ! -e "$hook_workspace/CLOUD.md" ]] || fail "installer created the retired CLOUD.md"
python3 - "$hook_codex/hooks.json" "$hook_claude/settings.json" <<'PYEOF'
import json
import subprocess
import sys
from pathlib import Path

codex, claude = (json.loads(Path(path).read_text()) for path in sys.argv[1:])
assert claude["keepSetting"] is True
codex_hooks, claude_hooks = (settings["hooks"]["UserPromptSubmit"] for settings in (codex, claude))
assert len(codex_hooks) == 2 and len(claude_hooks) == 1
assert codex_hooks[0]["hooks"][0]["command"] == "existing-hook"
assert codex_hooks[1] == claude_hooks[0]
command = claude_hooks[0]["hooks"][0]["command"]
payload = subprocess.check_output(command, shell=True, text=True, input='{"prompt":"Unrelated user text"}')
result = json.loads(payload)["hookSpecificOutput"]
assert result["hookEventName"] == "UserPromptSubmit"
assert "skill-router" in result["additionalContext"]
assert "load_task_context" in result["additionalContext"]
assert "Unrelated user text" not in payload
PYEOF

echo "all installer tests passed (${#all_skills[@]} skills, ${#personal_skills[@]} personal)"
