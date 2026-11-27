#!/usr/bin/env bash
# Install the eloquent skill into local agent discovery folders.
#
# Codex reads the repository as-is (SKILL.md plus agents/openai.yaml at the
# root), so --codex is a plain copy. Claude Code gets a rendered SKILL.md: the
# canonical file plus the Claude-only frontmatter and body from
# adapters/claude/overlay.md, merged by adapters/claude/render.py.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="${SKILL_ROOT:-$(cd "${SCRIPT_DIR}/.." && pwd)}"
SKILL_NAME="eloquent"
CLAUDE_TARGET="${HOME}/.claude/skills/${SKILL_NAME}"
CODEX_TARGET="${CODEX_HOME:-${HOME}/.codex}/skills/${SKILL_NAME}"
DO_CLAUDE=0
DO_CODEX=0
DRY_RUN=0
STAGE_ROOT=""

usage() {
  cat <<'USAGE'
Usage: adapters/install.sh (--claude | --codex | --all) [--dry-run] [--skill-root <path>]

Targets:
  --claude             Render the Claude Code skill into $HOME/.claude/skills/eloquent.
  --codex              Copy the Codex skill into ${CODEX_HOME:-$HOME/.codex}/skills/eloquent.
  --all                Both.

Options:
  --skill-root <path>  Repository root to install from. Defaults to this script's parent.
  --dry-run            Print actions without writing files.
  -h, --help           Show this help.

An existing target is moved to <harness home>/skill-backups/eloquent/ before the
new copy lands. Remove an install with: rm -rf <target>
USAGE
}

say() { printf '%s\n' "$*"; }
die() { printf 'Error: %s\n' "$*" >&2; exit 1; }
require_file() { [[ -f "$1" ]] || die "required file not found: $1"; }
require_dir() { [[ -d "$1" ]] || die "required directory not found: $1"; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --claude) DO_CLAUDE=1; shift ;;
    --codex) DO_CODEX=1; shift ;;
    --all) DO_CLAUDE=1; DO_CODEX=1; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    --skill-root)
      [[ $# -ge 2 ]] || die "--skill-root requires a path"
      SKILL_ROOT="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) die "unknown argument: $1 (see --help)" ;;
  esac
done

if [[ ${DO_CLAUDE} -eq 0 && ${DO_CODEX} -eq 0 ]]; then
  usage >&2
  die "pick a target: --claude, --codex, or --all"
fi

require_dir "${SKILL_ROOT}"
SKILL_ROOT="$(cd "${SKILL_ROOT}" && pwd)"
require_file "${SKILL_ROOT}/SKILL.md"
require_file "${SKILL_ROOT}/agents/openai.yaml"   # Codex adapter; must stay at the skill root
require_file "${SKILL_ROOT}/references/anti-patterns.md"
require_file "${SKILL_ROOT}/scripts/slop_scan.py"
require_dir "${SKILL_ROOT}/tests"
require_file "${SCRIPT_DIR}/claude/overlay.md"
require_file "${SCRIPT_DIR}/claude/render.py"

cleanup() { [[ -n "${STAGE_ROOT}" && -d "${STAGE_ROOT}" ]] && rm -rf "${STAGE_ROOT}"; return 0; }
trap cleanup EXIT

# Copy the skill payload into a staging directory. The Codex adapter
# (agents/openai.yaml) is included only for Codex; README, .gitignore, and
# adapters/ are repository files, not skill files.
stage_payload() {
  local stage="$1" with_codex="$2"
  mkdir -p "${stage}"
  cp "${SKILL_ROOT}/SKILL.md" "${stage}/SKILL.md"
  # A maintainer checkout may also hold ignored manuscripts in references/evidence.
  tar -C "${SKILL_ROOT}" --exclude 'references/evidence' -cf - references |
    tar -C "${stage}" -xf -
  cp -R "${SKILL_ROOT}/scripts" "${stage}/scripts"
  cp -R "${SKILL_ROOT}/tests" "${stage}/tests"
  if [[ "${with_codex}" -eq 1 ]]; then
    cp -R "${SKILL_ROOT}/agents" "${stage}/agents"
  fi
  find "${stage}" -type d -name __pycache__ -prune -exec rm -rf {} +
  find "${stage}" -type f \( -name '*.pyc' -o -name .DS_Store \) -delete
}

install_target() {
  local label="$1" target="$2" with_codex="$3" render="$4"

  if [[ ${DRY_RUN} -eq 1 ]]; then
    say "[dry-run] install ${label}: ${SKILL_ROOT} -> ${target}"
    if [[ ${render} -eq 1 ]]; then
      say "[dry-run] render SKILL.md with ${SCRIPT_DIR}/claude/overlay.md"
    fi
    if [[ -e "${target}" || -L "${target}" ]]; then
      say "[dry-run] back up existing ${target} first"
    fi
    return
  fi

  local stage="${STAGE_ROOT}/${label// /-}/${SKILL_NAME}"
  stage_payload "${stage}" "${with_codex}"
  if [[ ${render} -eq 1 ]]; then
    python3 "${SCRIPT_DIR}/claude/render.py" \
      "${SKILL_ROOT}/SKILL.md" "${SCRIPT_DIR}/claude/overlay.md" \
      --out "${stage}/SKILL.md"
    grep -q '\${CLAUDE_SKILL_DIR}/scripts/slop_scan.py' "${stage}/SKILL.md" \
      || die "rendered SKILL.md is missing the resolved scan path"
  fi

  if [[ -e "${target}" || -L "${target}" ]]; then
    local skills_parent backup_parent backup
    skills_parent="$(dirname "${target}")"
    backup_parent="$(dirname "${skills_parent}")/skill-backups/${SKILL_NAME}"
    mkdir -p "${backup_parent}"
    backup="${backup_parent}/${SKILL_NAME}.bak.$(date +%Y%m%d%H%M%S)"
    mv "${target}" "${backup}"
    say "Backed up existing ${label} skill to ${backup}"
  fi

  mkdir -p "$(dirname "${target}")"
  mv "${stage}" "${target}"
  say "Installed ${label} skill to ${target}"
}

say "Skill root: ${SKILL_ROOT}"
if [[ ${DRY_RUN} -eq 0 ]]; then
  STAGE_ROOT="$(mktemp -d "${TMPDIR:-/tmp}/eloquent-install.XXXXXX")"
fi

if [[ ${DO_CLAUDE} -eq 1 ]]; then
  install_target "Claude Code" "${CLAUDE_TARGET}" 0 1
fi
if [[ ${DO_CODEX} -eq 1 ]]; then
  install_target "Codex" "${CODEX_TARGET}" 1 0
fi

say ""
say "Verify on the next turn:"
if [[ ${DO_CLAUDE} -eq 1 ]]; then
  say "  Claude Code: /eloquent [draft path, text, or instruction]"
fi
if [[ ${DO_CODEX} -eq 1 ]]; then
  say '  Codex: mention $eloquent in a prompt'
fi
