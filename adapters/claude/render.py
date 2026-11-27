#!/usr/bin/env python3
"""Render the canonical SKILL.md into a Claude Code SKILL.md.

Claude Code expands ``${CLAUDE_SKILL_DIR}`` and ``$ARGUMENTS`` in skill content
and honors frontmatter keys such as ``argument-hint`` and ``allowed-tools``.
Codex does none of that, so the canonical file stays harness-neutral and this
script applies the Claude-specific parts at install time:

1. Frontmatter: keep the canonical keys, then append the overlay's keys. The
   overlay may not redefine ``name`` or ``description``.
2. Body: replace the skill-directory placeholder ``/path/to/eloquent`` with
   ``${CLAUDE_SKILL_DIR}``.
3. Append the overlay body after the canonical body.

Usage: render.py <SKILL.md> <overlay.md> [--out PATH]
"""
import argparse
import sys
from pathlib import Path

PLACEHOLDER = "/path/to/eloquent"
CLAUDE_SKILL_DIR = "${CLAUDE_SKILL_DIR}"
PROTECTED_KEYS = ("name", "description")


class RenderError(ValueError):
    """The inputs do not fit the render contract."""


def split_frontmatter(text, label):
    """Return (frontmatter lines, body) for a document that opens with ---."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        raise RenderError(f"{label}: expected a frontmatter block opening with ---")
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return lines[1:index], "\n".join(lines[index + 1:])
    raise RenderError(f"{label}: frontmatter block is not closed")


def frontmatter_keys(lines):
    return [line.split(":", 1)[0].strip()
            for line in lines
            if line and not line[0].isspace() and ":" in line]


def render(canonical, overlay):
    base_fm, base_body = split_frontmatter(canonical, "canonical SKILL.md")
    extra_fm, extra_body = split_frontmatter(overlay, "overlay")

    base_keys = frontmatter_keys(base_fm)
    for key in frontmatter_keys(extra_fm):
        if key in PROTECTED_KEYS or key in base_keys:
            raise RenderError(f"overlay may not redefine frontmatter key: {key}")
    if PLACEHOLDER not in base_body:
        raise RenderError(
            f"canonical body no longer contains {PLACEHOLDER}; "
            "update PLACEHOLDER in render.py or restore it in SKILL.md")

    body = base_body.replace(PLACEHOLDER, CLAUDE_SKILL_DIR).rstrip("\n")
    appendix = extra_body.strip("\n")
    parts = ["---", *base_fm, *extra_fm, "---", body]
    if appendix:
        parts.extend(["", appendix])
    return "\n".join(parts) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Render the canonical SKILL.md for Claude Code.")
    parser.add_argument("canonical", type=Path, help="path to the canonical SKILL.md")
    parser.add_argument("overlay", type=Path, help="path to adapters/claude/overlay.md")
    parser.add_argument("--out", type=Path, help="write here instead of stdout")
    args = parser.parse_args(argv)
    try:
        rendered = render(args.canonical.read_text(encoding="utf-8"),
                          args.overlay.read_text(encoding="utf-8"))
    except (OSError, RenderError) as exc:
        print(f"render.py: {exc}", file=sys.stderr)
        return 1
    if args.out:
        args.out.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
