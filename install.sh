#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd -P "$(dirname "$0")" && pwd)"
DRY_RUN=0
MODE="skills"
WORKSPACE=""
MANAGE_ACTION=""
INSTALL_OPENCODE_PLUGIN=0
INSTALL_PROMPT_HOOKS=0
PERSONAL=0
INSTALL_MCP=0
INSTALL_SHELL=0

while (($#)); do
  case "$1" in
    --prompt-hooks)
      INSTALL_PROMPT_HOOKS=1
      shift
      ;;
    --opencode-plugin)
      INSTALL_OPENCODE_PLUGIN=1
      shift
      ;;
    --mcp)
      INSTALL_MCP=1
      shift
      ;;
    --shell)
      INSTALL_SHELL=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --workspace)
      MODE="workspace"
      shift
      if (($#)) && [[ "$1" != --* ]]; then WORKSPACE="$1"; shift; else WORKSPACE="$PWD"; fi
      ;;
    --all)
      MODE="all"
      shift
      if (($#)) && [[ "$1" != --* ]]; then WORKSPACE="$1"; shift; else WORKSPACE="$PWD"; fi
      ;;
    --everything)
      MODE="all"
      PERSONAL=1
      INSTALL_MCP=1
      INSTALL_SHELL=1
      INSTALL_OPENCODE_PLUGIN=1
      INSTALL_PROMPT_HOOKS=1
      shift
      if (($#)) && [[ "$1" != --* ]]; then WORKSPACE="$1"; shift; else WORKSPACE="$PWD"; fi
      ;;
    --personal)
      PERSONAL=1
      shift
      ;;
    --list-workspaces)
      MODE="manage"
      MANAGE_ACTION="--list"
      shift
      ;;
    --forget-workspace)
      MODE="manage"
      MANAGE_ACTION="--forget"
      shift
      if (($#)) && [[ "$1" != --* ]]; then WORKSPACE="$1"; shift; else
        echo "--forget-workspace requires a path" >&2
        exit 2
      fi
      ;;
    *)
      printf 'Usage: ./install.sh [--dry-run] [--opencode-plugin] [--prompt-hooks] [--mcp] [--shell] [--personal] [--everything] [--workspace [PATH] | --all [PATH] | --list-workspaces | --forget-workspace PATH]\n' >&2
      exit 2
      ;;
  esac
done

if [[ "$MODE" == "manage" ]] && ((INSTALL_OPENCODE_PLUGIN || INSTALL_PROMPT_HOOKS || INSTALL_MCP || INSTALL_SHELL)); then
  echo "Plugin, prompt hook, MCP and shell installation cannot be combined with workspace registry management commands" >&2
  exit 2
fi

if [[ "$MODE" == "manage" ]]; then
  manage_args=(--source "$ROOT_DIR/agent-instructions" "$MANAGE_ACTION")
  if [[ "$MANAGE_ACTION" == "--forget" ]]; then manage_args+=("$WORKSPACE"); fi
  if ((DRY_RUN)); then manage_args+=(--dry-run); fi
  python3 "$ROOT_DIR/scripts/install_agent_instructions.py" "${manage_args[@]}"
  exit $?
fi

if [[ "$MODE" == "workspace" || "$MODE" == "all" ]]; then
  [[ -n "$WORKSPACE" ]] || WORKSPACE="$PWD"
  python_args=(--source "$ROOT_DIR/agent-instructions" --target "$WORKSPACE")
else
  python_args=(--source "$ROOT_DIR/agent-instructions" --refresh-registered)
fi
if ((DRY_RUN)); then python_args+=(--dry-run); fi
python3 "$ROOT_DIR/scripts/install_agent_instructions.py" "${python_args[@]}"

if ((INSTALL_OPENCODE_PLUGIN)); then
  opencode_args=(--source "$ROOT_DIR/opencode-plugin")
  if ((DRY_RUN)); then opencode_args+=(--dry-run); fi
  python3 "$ROOT_DIR/scripts/install_opencode_plugin.py" "${opencode_args[@]}"
fi

if ((INSTALL_PROMPT_HOOKS)); then
  hook_args=(--source "$ROOT_DIR/agent-instructions/prompt-context.json")
  if ((DRY_RUN)); then hook_args+=(--dry-run); fi
  python3 "$ROOT_DIR/scripts/install_prompt_hooks.py" "${hook_args[@]}"
fi

if ((INSTALL_MCP)); then
  mcp_args=(--source "$ROOT_DIR")
  if ((DRY_RUN)); then mcp_args+=(--dry-run); fi
  python3 "$ROOT_DIR/scripts/install_mcp.py" "${mcp_args[@]}"
fi

if ((INSTALL_SHELL)); then
  shell_args=()
  if ((DRY_RUN)); then shell_args+=(--dry-run); fi
  bash "$ROOT_DIR/shell/install.sh" "${shell_args[@]}"
fi

if [[ "$MODE" == "workspace" ]]; then
  exit 0
fi

# A skill is personal when its SKILL.md frontmatter declares personal: true.
# This keeps the installer free of any hardcoded personal-skill list so new
# personal skills can be added later by dropping in a marked skill folder.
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

shopt -s nullglob
copied=0
replaced=0
skill_count=0
for skill_file in "$ROOT_DIR"/*/SKILL.md; do
  [[ -f "$skill_file" ]] || continue
  skill_count=$((skill_count + 1))
done
if ((skill_count == 0)); then
  echo "No skill directories containing SKILL.md found in $ROOT_DIR" >&2
  exit 1
fi

for target in "$HOME/.agents/skills" "$HOME/.claude/skills" "$HOME/.kiro/skills"; do
  if ((DRY_RUN)); then printf 'Target: %s\n' "$target"; else mkdir -p "$target"; fi
  for skill_file in "$ROOT_DIR"/*/SKILL.md; do
    [[ -f "$skill_file" ]] || continue
    skill_dir="$(dirname "$skill_file")"
    skill_name="$(basename "$skill_dir")"
    if [[ "$PERSONAL" == "0" ]] && is_personal_skill "$skill_file"; then
      continue
    fi
    destination="$target/$skill_name"
    if ((DRY_RUN)); then
      if [[ -e "$destination" || -L "$destination" ]]; then printf 'Would remove existing skill: %s\n' "$destination"; fi
      printf 'Would copy %s to %s\n' "$skill_dir" "$target/"
      continue
    fi
    if [[ -e "$destination" || -L "$destination" ]]; then
      rm -rf -- "$destination"
      replaced=$((replaced + 1))
    fi
    cp -R -- "$skill_dir" "$target/"
    copied=$((copied + 1))
  done
done
printf '\nSkills found: %d\nSkill copies installed: %d\nExisting skill folders replaced: %d\n' "$skill_count" "$copied" "$replaced"
