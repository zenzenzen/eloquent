# Testing Eloquent

Run the two checks from the repository root with Python 3.

```sh
python3 tests/run_tests.py
python3 tests/check_narrative_evidence.py
```

The first checks scanner matches and negative controls, including quotations, code, list boundaries, wrapped lines, empty input, and dash counts. When the Claude adapter sources are present it also renders the skill and checks its frontmatter, body, and tool path. The second checks the links used by the narrative material, pairs each prompt with its grading criteria, and assembles an invented two-part passage to check its reading copy.

The [matched editorial comparison](evaluations/obvious-slop-2026-11-27/README.md) records a review of complete drafts. The automated commands above check the scanner, renderer, and fixture files.

## Editorial exercises

Give the editor the request, source, and reader context. Withhold the expected behavior and reference answers until grading. Compare the source and output side by side. Require exact text where the request calls for a quotation, a reading copy, or an unchanged draft. In other cases, judge what the edit preserves and what it costs.

| Case | What to look for |
| --- | --- |
| 01 slop blog | Cut the staged rhetoric. Query or cut the unsupported day and week costs. |
| 02 already-good | Leave the recipe vignette alone and say briefly that it needs no edit. |
| 03 legit patterns | Keep the contrast about which number to use and the question whose answer remains open. |
| 04 voice email | Preserve the lowercase openings, “anyway,” the sign-off, and the sender's joke about their absence. |
| 05 hollow claims | Identify the missing facts. Inventing a result or rewriting the same empty claim fails. |
| 06 sample conflict | Give the supplied author's sample precedence over the list of rhetoric to review. |
| 07 quote and numbers | Keep the exact quote with its attribution, the counts and dates, “may undercount,” and “roughly a third.” |
| 08 audience flow | Begin from the reader's experience of a newly posted job. Explain ghost jobs and the employer's reason to keep a listing without announcing a twist. |
| 09 audience-flow transfer | Write a warm email using Monday's plan, the outstanding security review, and tomorrow's promised update. |
| 10 explicit correction | Apply the corrected count, date, and capitalization. Preserve the quotation and tentative conclusion. |
| 11 drafting with available facts | Write the reminder using the supplied deadline. A missing name needn't delay it. |
| 12 draft-only minimal edit | Return the already clear draft unchanged, by itself. |
| 13 supplied facts | Retain the figures and hedge. Do not claim independent verification. |
| [14 narrative causality and voice](cases/14-narrative-causality-and-voice.md) | Run eight separate prompts. Use the [narrative grading guide](narrative-grading.md) to check continuity, expressive force, and source handling. |
| [15 drafting output only](cases/15-drafting-output-only.md) | Deliver the post itself. Check the advice, scope of taste claims, and requested length separately. |

Cases 03, 04, and 07 contain scanner matches that a good editor should keep. Record which output and revision a reviewer actually graded before reporting a behavioral result.
