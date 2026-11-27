# Where Eloquent needs a second look

Use Eloquent when you know what you want to say and need help saying it to a particular reader. Research the claim first if the facts are in doubt. A pilot’s attendance records can tell you how many people came back. You still need evidence to say why. [Pilot update fixture](../tests/cases/13-supplied-facts.md)

## Can it rescue an obviously bad AI draft?

We generated four deliberately overblown drafts and one clean note. GPT-6.2 Sol edited each once with the public Eloquent instructions (`.3-public.1`) and once with the same request alone. Two blind judgments agreed on every result. To pass, an edit had to clear the filler, preserve the facts and serve the original purpose. [Trial, passages and complete outputs](../tests/evaluations/obvious-slop-2026-11-27/README.md)

| Draft | With Eloquent | With the request alone |
| --- | --- | --- |
| Print-swap notice full of slogans | Kept the time, place, cost and exchange rule | Also passed |
| Board report claiming a 37.8% improvement and 61.4% cost saving | Kept the sprout counts and removed both unsupported percentages | Also passed |
| Memorial buried under grand metaphors | Kept the aunt’s line about her watch and the narrator’s answering gesture | Also passed |
| Donor update with no reportable event | Asked for a confirmed milestone and marked the gaps in the draft | Told donors that work was moving forward |
| Clean fridge note, scored separately | Returned it verbatim | Added “Please” and changed an apostrophe. The facts survived, but the edit missed the restraint criterion |

Both editors could strip “A conversation. A connection. A catalyst.” from a notice. The difference came when the donor copy had nothing underneath it. The unaided draft admitted it had no milestone *after* telling donors work was progressing. Eloquent gave the writer something to fill in before sending. That was one additional pass across four bad drafts. These were constructed examples on one model, with one edit per condition and model judges. [Donor draft and scoring criteria](../tests/evaluations/obvious-slop-2026-11-27/cases.json) · [Eloquent edit](../tests/evaluations/obvious-slop-2026-11-27/results/writers/update/eloquent.txt) · [Unaided edit](../tests/evaluations/obvious-slop-2026-11-27/results/writers/update/baseline.txt)

## Did it help compared with writing without the skill?

In a November 2026 comparison, Claude Opus 5.5 promised a choice of supplies the brief for a shirt-repair newsletter never offered. With the research baseline (`.3`), it stayed within the brief. Two blind model judges gave the newsletter a mean score of 6/6 with Eloquent and 3/6 without. On a coffee article, the Eloquent draft predicted how one coffee would taste. It scored 4.5/6 against 5/6 without the skill.

Those were the only two completed Claude tasks, one draft per task in each arm. On Codex, GPT-6.2 Sol produced seven drafts per arm, including repeat prompts. Every unaided draft earned 6/6. Eloquent tied four and scored lower on three. The judges scored fidelity, usefulness and language. The trial supplied the skill text directly, so these scores tell you how the drafts read once the model had the instructions. Automatic skill selection was a separate question. [Scores for each matched pair](../tests/evaluations/2026-11-27-matched-draft-scores.md)

## When someone needs to check your source

Try following the citation in the edit. In one trial, `.3` kept the dated settlement sheet behind a figure but dropped the tab and row needed to find it. Across ten paired edits from eight prompts, both `.3` and candidate `.4` passed all four edits testing unsupported claims. A reader could still find the evidence in two of four attribution edits with `.3` and four of four with `.4`. Adoption required a gain on both measures. The trial retained `.3`. [Claim and attribution trial](../revisions/2026-11-27.4/record.md)

## When a word changes what a reader can do

Check whether the reader still has the same choice. Candidate `.5` turned the option to use a ramp into an instruction to use it. [Notice trial](../revisions/2026-11-27.5/record.md)

## When the timing of a line matters

When you move a detail, reread the line that answers it. Candidate `.6` put three sentences between an image and a character’s reply. One judge felt the reply lost its timing. [Timing trial](../revisions/2026-11-27.6/record.md)

The `.7` voice guide is available by request. Two blinded GPT-6.2 Astra judges credited both `.3` and `.7` with completing the edit and preserving voice on all four creative passages. For source fidelity, `.3` passed four of four and `.7` passed three. In its explanation, `.7` capitalized a letter inside a quotation. GPT-6.2 Sol wrote one edit per version per passage on Codex. A separate Hermes check confirmed the host could retrieve the guide. [Voice guide and trial decision](../revisions/2026-11-27.7/record.md)

## When to use a different tool

- For API references, runbooks and code comments, use a technical-writing workflow that can check the instructions against the implementation. For plot, viewpoint or character decisions, use a fiction editor such as Authorly. Eloquent can help with a passage once you know what the scene should do. [Skill scope](../SKILL.md) · [Fiction craft and shared editorial rules](skill-updates.md)
- For an authorship question, look for provenance. Eloquent’s scanner flags phrases for an editor to reread. In one email fixture it flags a corporate verb that makes the joke work. Neither a hit count nor a clean scan establishes who wrote the text. [Worked email edit](../tests/backtest-v2-results.md) · [Scanner checks](../tests/README.md)
