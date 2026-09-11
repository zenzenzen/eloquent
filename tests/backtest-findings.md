# Backtest of `eloquent` v1 — 7 cases

Method: follow SKILL.md steps 1–6 verbatim on each case, then ask what the
instructions failed to tell me at the moment I had to decide.

## Case 01 — heavy slop blog (positive control)

v1 handles the rhetoric well. Two failures:

**F1 — inherited pseudo-precision.** The draft asserts "every unclear message
costs a day, every vague decision costs a week." Step 4 forbids *inventing*
specifics but says nothing about specifics the draft already asserts without
support. Following v1 literally, I kept them and promoted them from rhetorical
flourish to load-bearing claim — the edit made a fabrication *more* credible.

**F2 — no handling of collapse.** Removing the scaffolding cut the piece by ~65%.
v1 never says whether that's success or a signal to talk to the author.

## Case 02 — already-good prose (over-editing control)

**F3 — no stop condition.** Step 3 ("rewrite the rhetorical structure before
changing individual words") and step 5 ("vary sentence length and paragraph
shape") are unconditional instructions to act. Nothing in v1 authorizes
returning prose unchanged, and line 28 ("return the requested draft") means a
no-op edit is returned silently, so the user cannot tell whether the skill
examined the draft or gave up on it. A prose editor without an explicit
minimal-intervention rule will damage good writing.

## Case 03 — flagged patterns doing real work (false-positive control)

Passed, but only because I read `references/anti-patterns.md`, where the
keep-criteria live.

**F4 — guardrails are in the optional file.** SKILL.md line 21 loads
anti-patterns.md conditionally. Every "keep it when…" caveat sits inside that
file, so on any run that skips it, the skill degrades to a banned-phrase list.
The keep-test belongs in SKILL.md.

**F5 — "doing no real communicative work" is not operational.** No test is
given for it. A deletion test is checkable; that phrase is not.

## Case 04 — idiosyncratic voice email

Step 6 covers the ironic "leveraging my absence" (humor belonging to the voice).

**F6 — mechanical voice markers unnamed.** Lowercase sentence openings, the
one-word paragraph ("anyway."), the dash after the salutation, the "J" sign-off.
This is where "sounds like me" actually lives in email, and v1 never lists it as
preserved material, while "improve flow" invites normalizing all of it.

## Case 05 — slop concealing missing facts

**F7 — no terminal case.** Every sentence is a hollow claim. anti-patterns.md
says delete the sentence when the source supports nothing, which empties the
document. v1's boundary forbids fabrication but never says what to do instead,
and this is exactly the case where fabrication pressure peaks. The skill needs
an explicit exit: report which facts are missing.

## Case 06 — supplied sample contains flagged patterns

**F8 — precedence not stated where it collides.** Line 13 makes the sample the
voice authority; anti-patterns.md flags "here's the thing" and "think about it",
both of which are signatures of this author's published voice. v1 states the
principle in one file and contradicts it in another without ranking them.

## Case 07 — quote and load-bearing numbers

**F9 — hedges not protected.** Line 8 preserves "factual claims"; it never names
uncertainty, attribution, or quotation. Cutting "may undercount" and "roughly a
third" tightens the rhythm and silently strengthens the claim. The sibling
technical skill does say "uncertainty"; eloquent dropped it.

## Cross-cutting

**F10 — the description promises drafting; the workflow only edits.** Every step
presupposes an existing draft. There is no path for "write me this email."

**F11 — nothing is verifiable.** The sibling skill ships a lint script and a
before/after protocol. eloquent ships no check and no fixtures, so a regression
in the skill is undetectable.
