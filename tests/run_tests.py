#!/usr/bin/env python3
"""Regression tests for slop_scan.py and the Claude Code render.

The scanner's job is to locate candidates without crying wolf on good prose.
These tests pin that behavior: they assert the detector still finds the
constructions it should, and still stays silent on the negative controls.

The render checks run only from a repository checkout, where
adapters/claude/render.py exists. They pin the adapter contract: the canonical
SKILL.md stays harness-neutral, the Codex adapter stays in place, and the
rendered Claude Code copy preserves the canonical text.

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

# Each positive control puts the correction after the opening denial.
print("\nmulti-sentence contrasts")
for text in (
        "It's easy to treat that as decoration. It isn't.",
        "That label isn't just marketing. Origin shapes taste.",
        "You don't need a lab. You need two coffees.",
        "You don't need professional equipment, just a little structure.",
        "You don't need training to taste this. Mostly you need a fair comparison.",
        "You don't need a lab — you need two coffees.",
        "The second draft is not simply shorter. It is reorganized around the budget."):
    report = slop_scan.scan(text)
    check(f"formulaic-contrast: {text}", "formulaic-contrast" in categories(report),
          f"got {categories(report)}")

# These nearby constructions express ordinary denials, quantities, or requests.
for text in ("You don't need a permit for this.",
             "It isn't clear who signed the form.",
             "Replace the filter after 10 uses.",
             "I checked whether the back door was locked. It wasn't.",
             "If you don't need the receipt, just drop it in the recycling bin.",
             "You don't need to print your ticket, just show the QR code at the gate.",
             "You don't need a reservation for lunch. If you need a table for eight or more, call ahead.",
             "You don't need to bring food. You need to bring water, because the trail has no taps.",
             "The discount isn't only for students. Staff and retirees qualify too.",
             "If your sourdough came out flat, it's not just you.",
             "After a dozen eggs broke on the floor, the store moved the display.",
             "The engine failed after a hundred miles, so we waited for the tow truck.",
             "After a couple hundred test runs, the flaky test finally failed on CI.",
             "After about a dozen meetings, the committee approved the budget.",
             "Do you need a ride? You don't need to answer now. Do you need anything from the shop?",
             "The pool is not just for residents on weekends."):
    check(f"not flagged: {text}", slop_scan.scan(text)["count"] == 0,
          f"got {[h['match'] for h in slop_scan.scan(text)['hits']]}")

RENDER_PATH = ROOT / "adapters" / "claude" / "render.py"
OVERLAY_PATH = ROOT / "adapters" / "claude" / "overlay.md"
if RENDER_PATH.exists() and OVERLAY_PATH.exists():
    print("\nclaude adapter render")
    render_spec = importlib.util.spec_from_file_location("render", RENDER_PATH)
    render = importlib.util.module_from_spec(render_spec)
    render_spec.loader.exec_module(render)
    skill_dir = "${CLAUDE_SKILL_DIR}"

    canonical = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    overlay = OVERLAY_PATH.read_text(encoding="utf-8")
    codex_adapter = ROOT / "agents" / "openai.yaml"
    check("canonical SKILL.md stays harness-neutral",
          render.PLACEHOLDER in canonical
          and skill_dir not in canonical and "$ARGUMENTS" not in canonical)
    check("codex adapter agents/openai.yaml is still present",
          codex_adapter.is_file()
          and "display_name:" in codex_adapter.read_text(encoding="utf-8"))

    rendered = render.render(canonical, overlay)
    base_fm, base_body = render.split_frontmatter(canonical, "canonical")
    out_fm, out_body = render.split_frontmatter(rendered, "rendered")
    check("rendered frontmatter keeps the canonical keys first",
          out_fm[:len(base_fm)] == base_fm)
    check("rendered frontmatter adds argument-hint and allowed-tools",
          any(line.startswith("argument-hint:") for line in out_fm)
          and any(line.startswith("allowed-tools:")
                  and f"{skill_dir}/scripts/slop_scan.py" in line
                  for line in out_fm))
    check("placeholder becomes ${CLAUDE_SKILL_DIR} in the scan command",
          render.PLACEHOLDER not in rendered
          and f"python3 {skill_dir}/scripts/slop_scan.py" in out_body)
    expected_body = base_body.replace(render.PLACEHOLDER, skill_dir).rstrip("\n")
    check("canonical body survives verbatim apart from the placeholder",
          out_body.startswith(expected_body))
    check("overlay body is appended with the $ARGUMENTS placeholder",
          "$ARGUMENTS" in out_body[len(expected_body):])

    for label, bad_canonical, bad_overlay in (
            ("overlay cannot redefine name", canonical, "---\nname: other\n---\n"),
            ("overlay cannot redefine description", canonical,
             "---\ndescription: other\n---\n"),
            ("missing placeholder is an error",
             canonical.replace(render.PLACEHOLDER, "/elsewhere"), overlay),
            ("unclosed frontmatter is an error", "---\nname: x\nbody", overlay)):
        try:
            render.render(bad_canonical, bad_overlay)
            check(label, False, "no RenderError raised")
        except render.RenderError:
            check(label, True)
else:
    print("\nclaude adapter render: skipped (not a repository checkout)")

print(f"\n{checks} checks, {len(failures)} failure(s)")
sys.exit(1 if failures else 0)
