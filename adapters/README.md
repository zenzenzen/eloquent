# Adapters

`SKILL.md` at the repository root is the skill. It is written without
harness-specific syntax so that Codex and Claude Code can both load it. The
adapters are the small pieces each harness needs on top of it.

- `../agents/openai.yaml` — Codex. Display name, short description, and
  default prompt for Codex's skill picker. Codex expects this file at the
  skill root next to `SKILL.md`, so it lives there rather than here. A Codex
  install is a clone or copy of the repository; `install.sh --codex` does the
  copy.
- `claude/overlay.md` — Claude Code. Frontmatter keys Codex does not read
  (`argument-hint`, `allowed-tools`) and a short body section on `/eloquent`
  invocation and `$ARGUMENTS`. It is never installed as-is: `install.sh
  --claude` merges it into the canonical `SKILL.md` with `claude/render.py`.
- `claude/render.py` — the merge. Keeps the canonical frontmatter first,
  appends the overlay keys, replaces the placeholder path `/path/to/eloquent`
  with `${CLAUDE_SKILL_DIR}` so the scan command resolves wherever the skill
  is installed, then appends the overlay body. It refuses an overlay that
  redefines `name` or `description`, and fails if the placeholder disappears
  from `SKILL.md`.
- `install.sh` — copies `SKILL.md`, `references/`, `scripts/`, and `tests/`
  into the harness's skills directory, plus `agents/` for Codex. An existing
  install is moved to `~/.claude/skill-backups/eloquent/` or
  `~/.codex/skill-backups/eloquent/` first.
  A maintainer can keep local source manuscripts under `references/evidence/`.
  Both install targets exclude that directory.

## Rules

- Keep `SKILL.md` harness-neutral. `${CLAUDE_SKILL_DIR}`, `$ARGUMENTS`, and
  Claude-only frontmatter belong in `claude/overlay.md`; Codex would pass
  them through as literal text, and a literal `${CLAUDE_SKILL_DIR}` breaks the
  scan command there.
- `/path/to/eloquent` in `SKILL.md` is the skill-directory placeholder. Keep
  that exact string; the Claude render depends on it.
- Installed copies are snapshots. Re-run `install.sh` after editing
  `SKILL.md`, the references, or the scanner.
- `python3 tests/run_tests.py` checks the render contract from a checkout.

## Usage

```bash
adapters/install.sh --claude          # ~/.claude/skills/eloquent
adapters/install.sh --codex           # ${CODEX_HOME:-~/.codex}/skills/eloquent
adapters/install.sh --all --dry-run   # print the plan without writing
python3 adapters/claude/render.py SKILL.md adapters/claude/overlay.md   # preview
```
