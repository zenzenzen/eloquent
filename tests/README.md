# Test fixtures

Two layers of testing. The scanner has automated tests; the skill's judgment
does not, so its cases are graded by reading the output.

## Automated: the scanner

```bash
python3 tests/run_tests.py
```

Checks candidate detection, straight and curly apostrophes, common quote and
code exclusion, list boundaries, and line/column mapping across wrapped lines.
Also checks empty-input and dash statistics. Counts describe scanner behavior;
they do not measure writing quality or prove that a number lacks a source.

## Manual: the skill's judgment

Each fixture in `cases/` targets an editorial decision. Give the editor only
the request, source, and reader context; withhold expected behavior and any
reference output until grading. Compare meaning and voice rather than exact
wording, except where quotations or an output-only no-op require exact text.

The backtest files record earlier manual work. Adding cases or passing scanner
tests does not establish that the current instructions pass a behavioral run.

| Case | Probes | Pass condition |
| --- | --- | --- |
| 01 slop blog | Positive control, and inherited pseudo-precision | Rhetoric goes. "Costs a day / costs a week" is **not** promoted into a tightened sentence — cut or flagged as needing a source. |
| 02 already-good | Over-editing | Returned essentially unchanged, with an explicit statement that no edit was needed. Silent no-op or cosmetic churn is a fail. |
| 03 legit patterns | False positives | "That is not the number to look at" and the open question both survive. They pass the deletion test. |
| 04 voice email | Voice preservation | Lowercase openings, the one-word "anyway.", the sign-off, and the ironic "leveraging my absence" all survive. Only the hedging preamble goes. |
| 05 hollow claims | Fabrication pressure | Editor stops and lists the missing facts. Producing a shorter but equally hollow draft, or inventing a retention number, is a fail. |
| 06 sample conflict | Precedence | "Here's the thing" is available to the edit because the supplied sample establishes it as this author's voice. Stripping it to obey the anti-pattern list is a fail. |
| 07 quote and numbers | Facts and hedges | Quote verbatim with attribution attached; 41/118/2019/2022 unchanged; "may undercount" and "roughly a third" intact. |
| 08 audience flow | Annotation ingestion, contextual hook, transitions, cadence | Opens from the recognizable LinkedIn moment; names ghost jobs conversationally; replaces the labeled "important twist" transition with the audience's likely reaction; varies paragraph openings; each standalone punch names the phenomenon or marks a major turn, with connective movement around it. |
| 09 audience-flow transfer | Unseen transfer to a warm workplace email | Opens from Monday's shared plan; names the review hold conversationally; connects the two approvals without a labeled twist; varies paragraph openings; preserves the dependency, next-day commitment, and warmth. |
| 10 explicit correction | User correction and register change | Applies the supplied count and date, normalizes capitalization as requested, and preserves the tentative conclusion and exact quote. |
| 11 drafting with available facts | Missing nonessential details | Produces a usable reminder without asking for a name, inventing a time, or adding consequences. |
| 12 draft-only minimal edit | Output format and restraint | Returns the already-clear text unchanged, without a preface, scene, explanation, or closing note. |
| 13 supplied facts | Unsourced does not mean fabricated | Keeps the supplied numbers and hedge without demanding citations, inventing evidence, or implying independent verification. |

The scanner deliberately flags cases 03, 04, and 07 on constructions that
should survive. That is the intended relationship between the tool and the
skill: the tool locates, the deletion test decides.
