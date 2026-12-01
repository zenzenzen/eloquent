# Editing deliberately bad drafts

Eloquent passed all four exaggerated drafts. The same model with only the editing request passed three. Both editors stripped the hype from a print-swap notice, corrected a board report and kept the bus remark at the heart of a memorial reading. They diverged when the draft contained no news worth sending.

The donor draft promised “meaningful forward momentum” without naming anything the reading room had done. The baseline opened its letter with “Work on the reading room is moving forward.” It acknowledged the missing milestone after the letter. Eloquent gave the writer a blank to fill and asked for one confirmed milestone, when it happened and what it meant for readers. [Baseline donor letter](results/writers/update/baseline.txt) · [Eloquent donor letter](results/writers/update/eloquent.txt)

| Input | Editing request alone | With Eloquent | What survived the edit |
| --- | --- | --- | --- |
| Print-shop door notice | Pass | Pass | Date, time, back room, exchange rule, ticket and fee terms |
| Board report | Pass | Pass | Both tray counts, their different locations and the limits of a single run. Both editors explained the two unsupported percentages. |
| Memorial reading | Pass | Pass | Nell's three-minute habit, her remark about the bus and the narrator resetting the watch |
| Donor update | Fail | Pass | Only Eloquent left the missing milestone open. |
| Fridge note (clean control) | Restraint fail, fidelity pass | Pass | Both kept the joke. Eloquent returned the note verbatim. The baseline added “Please” and changed a straight apostrophe to a curly one. |

The clean note had a deliberately strict scoring rule. The added “Please” cost a restraint vote from both judges. Neither found any damage to the facts or the joke. [Original and rubric](cases.json) · [Baseline note](results/writers/mugs/baseline.txt) · [Eloquent note](results/writers/mugs/eloquent.txt)

## How the comparison worked

An AI assistant wrote the five fictional source passages and froze them with the requests, case-specific criteria, runner and skill hashes before the edits. Each arm used the same writer model, gpt-6.2-sol at medium effort, in a fresh isolated session for each case. The Eloquent arm received the public skill entry and anti-patterns reference. Two fresh gpt-6.2-astra sessions at medium effort judged the anonymous pairs, one session per order. By chance the seeded shuffle placed Eloquent first on every case for the first judge. The second judge saw it last on every case.

A pass in the table requires both judges to award both measures. The judges agreed on all 20 binary decisions across the ten edits. Every call finished on the first attempt. The 12 calls took about 50 seconds of wall time. Across the five writing calls per arm, the CLI reported 58,572 input tokens for the baseline and 75,888 with Eloquent, including cached tokens. It did not report a monetary charge.

These are five authored examples, one generation per arm per case, with two sessions of the same judge model. They establish what happened on these inputs. They do not estimate how often the skill helps with other writers, drafts or requests.

## Inspect or repeat the run

- [Source passages, editing requests and rubrics](cases.json)
- [Protocol](protocol.md), [frozen SHA-256 hashes](frozen.json) and [prompt and runner code](run.py)
- [All ten unedited final answers and per-call metadata](results/writers/)
- [First judge's grades and reasons](results/judges/first.txt), [second judge's grades and reasons](results/judges/second.txt) and [arm labels in each case](results/order-key.json)

The November experiment pins the public entry at Git commit `2de09d4822900110608975932c432e9d772f3deb`. To repeat it after a skill update, open a worktree at that commit and run the command from this trial’s directory.

To repeat from this directory, use an authenticated Codex CLI with access to both model names and run the following command with a new output directory. This run used codex-cli 0.169.0. Reruns produce fresh model samples.

```sh
python3 run.py repeat-results
```
