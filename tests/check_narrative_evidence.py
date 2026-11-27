#!/usr/bin/env python3
"""Check the public narrative prompts, reading copy, rubric, and local links."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
GUIDE = ROOT / "references/narrative-causality-and-voice.md"
INDEX = ROOT / "tests/README.md"
CASES = ROOT / "tests/cases/14-narrative-causality-and-voice.md"
RUBRIC = ROOT / "tests/narrative-grading.md"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def fenced_text_after(text, heading):
    pattern = rf"^{re.escape(heading)}\n\n```text\n(.*?)\n```$"
    matches = re.findall(pattern, text, flags=re.MULTILINE | re.DOTALL)
    require(len(matches) == 1, f"Expected one text sample under {heading!r}")
    return matches[0]


def check_fixtures():
    prompts = CASES.read_text(encoding="utf-8")
    rubric = RUBRIC.read_text(encoding="utf-8")
    expected = [f"N{number:02d}" for number in range(1, 9)]
    prompt_ids = re.findall(r"^## (N\d+) — .+$", prompts, flags=re.MULTILINE)
    rubric_ids = re.findall(r"^\| (N\d+) \|", rubric, flags=re.MULTILINE)
    require(prompt_ids == expected, f"Unexpected prompt IDs: {prompt_ids}")
    require(rubric_ids == expected, f"Unexpected rubric rows: {rubric_ids}")

    first = fenced_text_after(prompts, "### First message").splitlines()
    rest = fenced_text_after(prompts, "### Continuation").splitlines()
    # The first line of each message addresses the editor. The last line of
    # the first selection is an incomplete sentence repeated in full below it.
    require(len(first) >= 3 and len(rest) >= 2, "Missing N07 story text")
    partial = first[-1]
    require(bool(partial) and rest[1].startswith(partial) and rest[1] != partial,
            "N07 continuation must complete the partial sentence")
    assembled = "\n".join(first[1:-1] + rest[1:])
    grading_copy = fenced_text_after(rubric, "### N07 reading copy")
    require(assembled == grading_copy, "N07 reading copy differs from messages")
    return len(expected)


def check_links():
    paths = (SKILL, GUIDE, INDEX, CASES, RUBRIC)
    links = set()
    for path in paths:
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if target.startswith("#") or "://" in target:
                continue
            destination = (path.parent / target.split("#", 1)[0]).resolve()
            require(destination.is_file(),
                    f"Broken link in {path.relative_to(ROOT)}: {target}")
            links.add((path, destination))
    for origin, destination in ((SKILL, GUIDE), (INDEX, CASES), (INDEX, RUBRIC)):
        require((origin, destination) in links,
                f"{origin.relative_to(ROOT)} must link to {destination.relative_to(ROOT)}")
    return len(links)


if __name__ == "__main__":
    cases = check_fixtures()
    links = check_links()
    print(f"PASS: {cases} narrative prompts paired with rubric rows, "
          f"exact N07 reading copy, {links} distinct local links")
