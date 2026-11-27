#!/usr/bin/env python3
"""Locate candidate AI-style rhetoric in prose, with line numbers.

A locator, not a verdict. Good prose produces hits. Every hit needs the
deletion test from SKILL.md before you touch it.
"""
import argparse
import json
import re
import sys
from pathlib import Path

PATTERNS = [
    ("manufactured-reveal", r"here'?s the thing|what (?:no ?one|nobody) (?:talks about|tells you)|the (?:uncomfortable|hard|inconvenient) truth|the dirty (?:little )?secret|the real (?:problem|question|issue|reason) (?:is|was)|but here'?s (?:the|what)"),
    ("formulaic-contrast", r"(?:is|'s|was|are|were)(?:n'?t| not)(?: really| just| about| simply)?(?: \w+){1,5}[,;]\s*(?:it|that|they)(?:'?s| is| was| are| were)\b|the (?:question|answer|problem) is not\b|is(?:n'?t| not) just \w+[ ,]*(?:—|--|but|it'?s)"
     # A belief set up for denial, then a bare denial: "It's easy to treat that
     # as decoration. It isn't." A bare "It wasn't." after a plain question or
     # check is ordinary narration, so a setup phrase is required.
     r"|\b(?:(?:easy|tempting) to|may (?:seem|look|sound)|might (?:think|assume)|you'?d (?:think|assume)|(?:sounds?|looks?) like)\b[^.!?]{0,80}[.!?]\s+(?:it|that|this|they)(?:(?:'s|'re| is| was| are| were) not|(?: is| was| are| were)n'?t)(?: (?:true|so|the case))?[.!]"
     # A sentence-final "isn't just X." whose correction follows in the next
     # sentence. Scope statements ("isn't only for students", "not just you")
     # are excluded.
     r"|(?:\b(?:is|are|was|were)(?:n'?t| not)|'s not) (?:just|merely|simply) (?!(?:for|you|me|us|them|him|her|about|because|in|on|at|to|with)\b)(?:\w+ ){0,2}\w+[.!]"
     # "You don't need X. You need Y.", "..., just Y." and "... — you need Y."
     # Anchored to a sentence start; "need to <verb>" is usually an
     # instruction ("You don't need to print your ticket") and is skipped.
     r"|(?:^|(?<=[.!?] )|(?<=[.!?]  ))you (?:do not|don'?t) need (?!to\b(?! be\b))[^.!?;,—]{1,60}(?:[.!?;]\s+(?:(?:mostly|all|really|just) )?you (?:just |only |really )?need\b|,\s*just\b|\s*(?:—|--)\s*you (?:just |only )?need\b)"),
    ("rhetorical-scaffold", r"let that sink in|think about (?:it|that)|^\s*what if\b|the result\?|here(?:'?s| is) why (?:this|that) matters|and (?:that|that'?s) okay\b|but (?:first|wait)[,.]"),
    ("vague-gravitas", r"the (?:implications|stakes|ramifications) are|this (?:really )?matters\b|the reasons are structural|significant (?:step|leap|shift) forward|meaningful (?:impact|improvement|change)|(?:early )?signals are (?:encouraging|positive)|across the board\b|positions? (?:us|them|you) well\b|substantial improvements?"),
    ("marketing-filler", r"\b(?:seamless(?:ly)?|robust|game[- ]chang(?:er|ing)|cutting[- ]edge|world[- ]class|revolutionary|unlock(?:s|ing)? (?:the )?(?:power|potential)|deep dive|at scale|best[- ]in[- ]class)\b"),
    ("hedging-preamble", r"it(?:'?s| is) (?:important|worth) (?:to )?(?:note|noting|mention|remember|considering|consider)|needless to say|as we all know|at the end of the day|when it comes to\b"),
    ("nominal-filler", r"\b(?:leverag(?:e|ing)|utiliz(?:e|ing)|facilitat(?:e|ing))\b|in order to\b|\b(?:furthermore|moreover|additionally)\b"),
    ("closing-inflation", r"in (?:the end|conclusion)[,.]|ultimately[,.]|at its core[,.]|one thing is clear|the (?:takeaway|bottom line) is"),
    ("pseudo-precision", r"\b\d{1,3}(?:\.\d+)?%|\bcosts? (?:a|an|one) (?:day|week|month|hour)\b|\b(?:three|four|five|several) (?:key |main )?reasons\b"),
]

# Match typographic apostrophes without changing the reported source text.
COMPILED = [(name, re.compile(rx.replace("'", "['’]"), re.I))
            for name, rx in PATTERNS]


def strip_code(text):
    """Mask common Markdown code forms without shifting source coordinates.

    This is a prose scanner, not a full Markdown parser. Fence delimiters
    must match in kind and the closing run must be at least as long.
    """
    def blank(match):
        return re.sub(r"[^\r\n]", " ", match.group(0))

    lines = []
    fence = None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})([^\r\n]*)", line)
        if fence is not None:
            if (marker and marker[1][0] == fence[0]
                    and len(marker[1]) >= fence[1] and not marker[2].strip()):
                fence = None
            lines.append(re.sub(r"[^\r\n]", " ", line))
        elif marker and (marker[1][0] == "~" or "`" not in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            lines.append(re.sub(r"[^\r\n]", " ", line))
        elif re.match(r"^(?: {4}|\t)", line):
            lines.append(re.sub(r"[^\r\n]", " ", line))
        else:
            lines.append(line)

    text = "".join(lines)
    # Equal-length backtick runs can surround shorter literal runs.
    return re.sub(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", blank, text, flags=re.S)


def word_count(text):
    return len(re.findall(r"[A-Za-z][A-Za-z'’/-]*", text))


def quoted_spans(text):
    """Ranges covered by quotation marks. Quoted material is not the editor's."""
    return [m.span() for m in re.finditer(r"\"[^\"]+\"|“[^”]+”", text)]


def blocks(text):
    """Group wrapped lines into paragraphs, keeping an offset->line map.

    Sentences routinely wrap across lines in hard-wrapped markdown, so
    scanning line by line misses any construction that straddles a break.
    """
    result = []
    current, origins = [], []
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            if current:
                result.append((" ".join(current), origins))
                current, origins = [], []
            continue
        # A wrapped line continues its item; a new item starts a new block.
        if current and re.match(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", line):
            result.append((" ".join(current), origins))
            current, origins = [], []
        body = re.sub(r"^\s*(?:[-*+]\s+|\d+[.)]\s+|>\s*)", "", line).strip()
        offset = sum(len(part) + 1 for part in current)
        origins.append((offset, lineno, max(line.find(body), 0)))
        current.append(body)
    if current:
        result.append((" ".join(current), origins))
    return result


def locate(index, origins):
    """Map a character offset inside a joined block back to line and column."""
    line, column = origins[0][1], index + 1
    for offset, lineno, indent in origins:
        if index >= offset:
            line, column = lineno, index - offset + indent + 1
        else:
            break
    return line, column


def scan(raw):
    text = strip_code(raw)
    hits = []
    for joined, origins in blocks(text):
        protected = quoted_spans(joined)
        for name, rx in COMPILED:
            for match in rx.finditer(joined):
                if any(start <= match.start() < end for start, end in protected):
                    continue
                line, column = locate(match.start(), origins)
                hits.append({
                    "line": line,
                    "column": column,
                    "category": name,
                    "match": re.sub(r"\s+", " ", match.group(0)).strip(),
                    "context": joined[max(0, match.start() - 30):match.end() + 30],
                })
    words = word_count(text)
    denominator = max(words, 1)
    em_dashes = text.count("—")
    return {
        "words": words,
        "hits": sorted(hits, key=lambda h: (h["line"], h["column"])),
        "count": len(hits),
        "per_1000_words": round(len(hits) * 1000 / denominator, 1),
        "em_dashes": em_dashes,
        "em_dashes_per_1000_words": round(em_dashes * 1000 / denominator, 1),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--quiet", action="store_true", help="totals only")
    args = parser.parse_args()

    inputs = ([(str(p), p.read_text(encoding="utf-8")) for p in args.files]
              if args.files else [("stdin", sys.stdin.read())])
    reports = {name: scan(text) for name, text in inputs}

    if args.json:
        print(json.dumps(reports, indent=2))
        return

    for name, report in reports.items():
        print(f"{name}: words={report['words']} hits={report['count']} "
              f"per_1000={report['per_1000_words']} "
              f"em_dashes={report['em_dashes']}")
        if not args.quiet:
            for hit in report["hits"]:
                print(f"  {hit['line']}:{hit['column']} [{hit['category']}] "
                      f"{hit['match']!r}")
            if report["hits"]:
                print("  -- locator only; apply the deletion test to each hit")


if __name__ == "__main__":
    main()
