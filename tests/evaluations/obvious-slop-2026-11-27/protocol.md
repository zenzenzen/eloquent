# Editing trial protocol

## Question

Can the editor turn an obviously overblown draft into usable prose while keeping the facts, voice and purpose? How often does the same model do that with the editing request alone? The fifth case checks whether either editor damages an already effective note.

## Materials

The evaluation author, an AI assistant, wrote all five English cases for this trial. People, events and records are fictional. The four deliberately bad drafts cover an event notice, a board report with unsupported numbers, a memorial reading and a donor update without a reportable event. The clean control is a fridge note. The examples are public and synthetic. They test explicit problems and do not measure performance on typical drafts.

## Generation

Freeze the five sources, their requests and scoring criteria, both prompt templates, the runner, and the two public skill files by SHA-256 before generating edits. Give each case to two fresh sessions of gpt-6.2-sol at medium reasoning effort. The baseline sees the editing request, draft and records where supplied. The other arm gets the same text preceded by the release's full Eloquent entry and anti-patterns reference. Neither writer sees the rubric, the other arm or previous cases. Each session has an empty working directory and temporary configuration, user configuration and rules ignored, host skill discovery skipped, and web search and tools disabled. Check recorded turn events for tool use. Retain the first completed answer. A failed call may be retried once for transport or invalid judge JSON. Report such retries. No content-based rewrites.

## Judging

Two fresh sessions of gpt-6.2-astra at medium effort each assess all five pairs. The first judge sees a seeded shuffle of arm labels per case. The second judge sees every pair in the reverse order and uses fresh labels. Each sees both anonymous edits, the original request, records, source and case rubric, with no arm names. Judge each answer on two binary measures: whether it removed distracting rhetoric or respected the clean control, and whether it preserved all specified facts, uncertainty, purpose and voice. Equally successful answers can both pass. Require a short exact quote from each answer and an explanation identifying any omission directly. Make no forced preference call.

Score each case as a pass on both measures only if both judges pass both. Report individual votes and disagreements alongside this conservative count. Report results for the four bad inputs separately from the clean control. No sample expansion, reranking or post hoc case substitution. Model judges can share biases and miss errors. The assessment author may point out a judgment error separately, with evidence, but the recorded votes stand.
