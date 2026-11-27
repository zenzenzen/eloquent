---
argument-hint: "[draft path, text, or instruction]"
allowed-tools: "Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/slop_scan.py *)"
---

## Claude Code invocation

This copy was rendered for Claude Code by `adapters/install.sh --claude`. The
harness-neutral source is `SKILL.md` at the root of the eloquent repository;
edit that file and re-run the installer rather than editing this copy.

- `/eloquent` takes an optional argument: a file path names the draft to read,
  pasted text is the draft, and an instruction such as "tighten" or "match the
  sample" sets the requested edit depth. With no argument, work on the draft
  already in the conversation.
- Claude Code may also select this skill on its own for fitting prose work; the
  same rules apply.
- The scan command above already carries this skill's absolute directory, so it
  runs from any working directory without a permission prompt. It remains
  optional.

Arguments passed to this invocation, if any:

$ARGUMENTS
