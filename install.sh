#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DRY_RUN=0
FORCE=0
SKIP_MCP=0
WITH_DEV=0
INSTALL_CODEX=1
INSTALL_CLAUDE=1

usage() {
  cat <<'EOF'
MGMT-Paper-Skills installer

Usage:
  ./install.sh [--dry-run] [--force] [--skip-mcp] [--with-dev] [--codex-only|--claude-only]

What it does:
  1. Symlink every */SKILL.md directory into ~/.codex/skills and ~/.claude/skills.
  2. Optionally create .venv folders and install MCP modules in editable mode.
  3. Generate build/mcp/claude_desktop_config.generated.json.
  4. Run the workspace validator.

Options:
  --dry-run     Print actions without changing files.
  --force       Replace existing symlinks; move existing real directories to a timestamped backup.
  --skip-mcp    Skip Python virtualenv and MCP editable installs.
  --with-dev    Install MCP modules with development/test extras.
  --codex-only  Install only Codex skills.
  --claude-only Install only Claude skills.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=1 ;;
    --force) FORCE=1 ;;
    --skip-mcp) SKIP_MCP=1 ;;
    --with-dev) WITH_DEV=1 ;;
    --codex-only) INSTALL_CLAUDE=0 ;;
    --claude-only) INSTALL_CODEX=0 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage; exit 2 ;;
  esac
  shift
done

run() {
  if [[ "$DRY_RUN" == "1" ]]; then
    printf '[dry-run]'
    printf ' %q' "$@"
    printf '\n'
  else
    "$@"
  fi
}

ensure_dir() {
  [[ "$DRY_RUN" == "1" ]] && echo "[dry-run] mkdir -p $1" || mkdir -p "$1"
}

link_skill() {
  local src="$1"
  local target_dir="$2"
  local name
  local dest
  local backup
  name="$(basename "$src")"
  dest="$target_dir/$name"

  ensure_dir "$target_dir"
  if [[ -L "$dest" ]]; then
    run ln -sfn "$src" "$dest"
  elif [[ -e "$dest" ]]; then
    if [[ "$FORCE" != "1" ]]; then
      echo "skip existing non-symlink: $dest"
      return
    fi
    backup="${dest}.backup.$(date +%Y%m%d%H%M%S)"
    run mv "$dest" "$backup"
    run ln -s "$src" "$dest"
  else
    run ln -s "$src" "$dest"
  fi
}

install_skills() {
  echo "Installing skills..."
  while IFS= read -r skill_file; do
    skill_dir="$(dirname "$skill_file")"
    [[ "$INSTALL_CODEX" == "1" ]] && link_skill "$skill_dir" "$HOME/.codex/skills"
    [[ "$INSTALL_CLAUDE" == "1" ]] && link_skill "$skill_dir" "$HOME/.claude/skills"
  done < <(find "$ROOT" -mindepth 2 -maxdepth 2 -name SKILL.md -print | sort)
}

install_mcp() {
  [[ "$SKIP_MCP" == "1" ]] && return
  echo "Installing MCP modules..."
  local modules=(mgmt-paper-local-analysis-mcp mgmt-paper-nsfc-mcp mgmt-paper-cn-academic-search-mcp mgmt-paper-cn-finance-data-mcp mgmt-paper-research-visuals-mcp)
  local module package_spec
  for module in "${modules[@]}"; do
    [[ -f "$ROOT/$module/pyproject.toml" ]] || continue
    run python3 -m venv "$ROOT/$module/.venv"
    package_spec="$ROOT/$module"
    if [[ "$WITH_DEV" == "1" ]]; then
      package_spec="$ROOT/$module[dev]"
      [[ "$module" == "mgmt-paper-local-analysis-mcp" ]] && package_spec="$ROOT/$module[dev,plot]"
    fi
    run "$ROOT/$module/.venv/bin/python" -m pip install -e "$package_spec"
  done
}

generate_config() {
  echo "Generating MCP config snippet..."
  ensure_dir "$ROOT/build/mcp"
  if [[ "$DRY_RUN" == "1" ]]; then
    echo "[dry-run] python3 scripts/generate_mcp_config.py > build/mcp/claude_desktop_config.generated.json"
  else
    python3 "$ROOT/scripts/generate_mcp_config.py" > "$ROOT/build/mcp/claude_desktop_config.generated.json"
  fi
}

validate() {
  echo "Validating workspace..."
  run python3 "$ROOT/scripts/validate_workspace.py"
}

install_skills
install_mcp
generate_config
validate

echo "Done. Review build/mcp/claude_desktop_config.generated.json for MCP client setup."
