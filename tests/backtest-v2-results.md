# v2 re-test — worked outputs

## Case 01 (F1: inherited pseudo-precision)

v2's "Unsupported specifics" rule fires. Output:

> Remote work is a writing problem. Companies buy the tools, mandate the
> standups, and track the hours, and none of that touches what separates
> distributed teams that work from the ones that quietly come apart. When you
> cannot tap someone on the shoulder, every unclear message has to be resolved
> in writing, one round trip at a time.

Flagged to the user: the draft asserted that an unclear message "costs a day"
and a vague decision "costs a week." Left out rather than tightened around —
they need a source. Under v1 I kept both and made them read as researched.

## Case 02 (F3: no stop condition)

v2 output: returned unchanged, plus "No edit needed. The index-card detail and
the forty-degrees-cold ending are doing the work; the two em dashes are the
voice, not a habit." v1 returned a silent no-op or invited restructuring.

## Case 04 (F6: mechanical voice markers)

One cut. Everything else preserved, including the ironic corporate-speak:

> anyway. this feedback is coming from someone who will not be in the room, so
> weight accordingly. leveraging my absence, as it were.

Lowercase openings, the one-word paragraph, the dash after the salutation, and
the "J" sign-off all survive because v2 lists them as protected material. The
scanner flags "leveraging" — the deletion test keeps it, since removing it kills
the joke.

## Case 05 (F7: terminal case)

v2 stops instead of producing a shorter hollow draft:

> Every sentence here is a claim without a fact behind it, so there is nothing
> to edit yet. To write this, I need: what specifically changed in the flow;
> retention before and after, over what window, for which cohort; and the
> milestone "next phase of growth" refers to. Give me those and this is four
> good sentences.

## Case 06 (F8: precedence)

Precedence list resolves it: the sample outranks the anti-pattern file, so
"Here's the thing" is available. The edited draft opens with it and the
anti-pattern list does not override.

## Case 07 (F9: hedges)

"Never change" now names hedges, quotations, and attributions explicitly. Quote
verbatim, 41/118/2019/2022 intact, "may undercount" and "roughly a third"
retained. Only the surrounding "What no one talks about" / "the implications are
significant" / "Here is why this matters" scaffolding is removed.

## Scanner

19/19 automated tests pass. Case 02 (good prose) produces zero hits, which was
the detector's hardest requirement.
