#!/usr/bin/env python3
"""Regression tests for slop_scan.py against the bundled fixtures.

The scanner's job is to locate candidates without crying wolf on good prose.
These tests pin that behavior: they assert the detector still finds the
constructions it should, and still stays silent on the negative controls.

Run: python3 tests/run_tests.py
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "tests" / "cases"

spec = importlib.util.spec_from_file_location(
    "slop_scan", ROOT / "scripts" / "slop_scan.py")
slop_scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(slop_scan)

failures = []
checks = 0


def check(name, condition, detail=""):
    global checks
    checks += 1
    if condition:
        print(f"  pass  {name}")
    else:
        print(f"  FAIL  {name} {detail}")
        failures.append(name)


def scan_case(filename):
    return slop_scan.scan((CASES / filename).read_text(encoding="utf-8"))


def categories(report):
    return {hit["category"] for hit in report["hits"]}


print("negative controls")
good = scan_case("02-already-good.md")
check("competent human prose yields no hits", good["count"] == 0,
      f"got {good['count']}: {[h['match'] for h in good['hits']]}")

check("quoted material is protected",
      slop_scan.scan('He wrote: "the implications are significant."')["count"] == 0)
check("curly-quoted material is protected",
      slop_scan.scan("She said “let that sink in” once.")["count"] == 0)
check("fenced code is excluded",
      slop_scan.scan("```\nHere's the thing\n```\n")["count"] == 0)
check("inline code is excluded",
      slop_scan.scan("Set `here's the thing` as the flag.")["count"] == 0)
check("plain negation is not a formulaic contrast",
      slop_scan.scan("She wasn't being coy.")["count"] == 0)

for label, source in (
    ("tilde fence", "~~~text\nHere's the thing\n~~~\n"),
    ("long fence containing shorter fences", "````text\n```\nHere's the thing\n```\n````\n"),
    ("unclosed fence", "```text\nHere's the thing\n"),
    ("inline code with embedded backticks", "Use ``a `robust` option`` here."),
):
    check(f"{label} is excluded", slop_scan.scan(source)["count"] == 0)

check("separate bullet items are not joined into a phrase",
      slop_scan.scan("- Here's\n- the thing\n")["count"] == 0)
check("separate numbered items are not joined into a phrase",
      slop_scan.scan("1. Here's\n2. the thing\n")["count"] == 0)

print("\npositive controls")
slop = scan_case("01-slop-blog.md")
check("heavy slop draft is flagged broadly", slop["count"] >= 8, f"got {slop['count']}")
check("manufactured reveals detected", "manufactured-reveal" in categories(slop))
check("vague gravitas detected", "vague-gravitas" in categories(slop))
check("unsupported duration flagged as pseudo-precision",
      any(h["match"] == "costs a day" for h in slop["hits"]))

for straight in ("Here's the thing: plans change.",
                 "It's important to note the date.",
                 "This isn't just software, it's a service."):
    curly = straight.replace("'", "’")
    a, b = slop_scan.scan(straight), slop_scan.scan(curly)
    check(f"curly apostrophe parity: {straight}",
          a["count"] > 0 and categories(a) == categories(b)
          and [(h["line"], h["column"]) for h in a["hits"]]
          == [(h["line"], h["column"]) for h in b["hits"]])

hollow = scan_case("05-hollow-claims.md")
check("hollow draft is entirely gravitas",
      categories(hollow) == {"vague-gravitas"}, f"got {categories(hollow)}")

print("\nline mapping")
wrapped = scan_case("03-legit-patterns.md")
check("contrast spanning a line wrap is found",
      any(h["category"] == "formulaic-contrast" for h in wrapped["hits"]),
      "wrapped sentences must be joined before matching")

quoted = scan_case("07-quote-and-numbers.md")
check("numbers inside the quotation are not flagged",
      not any(n in h["match"] for h in quoted["hits"] for n in ("41", "118")))
check("contrast outside the quotation is reported on its own line",
      any(h["category"] == "formulaic-contrast" and h["line"] == 10
          for h in quoted["hits"]),
      f"got {[(h['line'], h['category']) for h in quoted['hits']]}")

listed = slop_scan.scan("- Here's the thing\n")
check("list marker does not shift the column",
      listed["hits"] and listed["hits"][0]["column"] == 3,
      f"got {listed['hits'][0]['column'] if listed['hits'] else 'no hit'}")

wrapped_list = slop_scan.scan("- Here's\n  the thing: plans change.\n")
check("wrapped text in one list item remains searchable",
      any(h["line"] == 1 and h["column"] == 3
          and h["category"] == "manufactured-reveal"
          for h in wrapped_list["hits"]))

after_fence = slop_scan.scan("~~~~text\n~~~\nHere's the thing\n~~~~\n  Here’s the thing: prose.\n")
check("fence length and following prose coordinates are preserved",
      after_fence["count"] == 1
      and after_fence["hits"][0]["line"] == 5
      and after_fence["hits"][0]["column"] == 3
      and after_fence["hits"][0]["match"] == "Here’s the thing")

inline_source = "Use ``robust `code` ``. Here's the thing: prose."
inline = slop_scan.scan(inline_source)
check("inline masking preserves following column",
      inline["count"] == 1
      and inline["hits"][0]["column"] == inline_source.index("Here's") + 1)

print("\nreport accuracy")
empty = slop_scan.scan("")
check("empty input reports zero words and finite zero rates",
      empty["words"] == 0 and empty["per_1000_words"] == 0
      and empty["em_dashes_per_1000_words"] == 0)
check("en dashes are not counted as em dashes",
      slop_scan.scan("Ages 10–12 joined — with a parent.")["em_dashes"] == 1)

print("\nrobustness")
for label, text in (("empty", ""), ("one char", "x"), ("newlines", "\n\n\n")):
    try:
        slop_scan.scan(text)
        check(f"{label} input does not crash", True)
    except Exception as exc:  # noqa: BLE001
        check(f"{label} input does not crash", False, repr(exc))

print(f"\n{checks} checks, {len(failures)} failure(s)")
sys.exit(1 if failures else 0)
