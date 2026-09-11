# Eloquent
Do you cringe at "Yes, you're absolutely right!" "load-bearing" "it's not X, it's Y"?
Me too. Haaaate it with a passion.

So I made Eloquent: a Codex skill for editing and drafting prose that sounds like it
was written for a real reader. It cuts formulaic rhetoric without flattening
the author's voice or quietly changing the facts.

Use it for emails, essays, newsletters, narrative documents, and public-facing
copy. It is not intended for technical documentation, API references, runbooks,
or code comments.

## What it protects

- Facts, dates, numbers, quotations, hedges, and attributions.
- The writer's established voice, including deliberate fragments, lowercase
  openings, sign-offs, and idiosyncratic punctuation.
- A real contrast, question, joke, or cadence when it does work for the reader.

The skill uses a deletion test: remove a phrase, then keep it only if the
meaning, emphasis, or reader's understanding needs it.

## Samples

### From AI-style slop to a clear update

This fictional example represents the kind of generic, over-polished language
an AI writing assistant can produce. It is not attributed to a specific model.

**Draft**

> In today's rapidly evolving landscape, we're thrilled to share a pivotal
> milestone: 18 customers completed onboarding this week. This isn't just a
> number — it's a testament to the transformative momentum behind our
> customer-first journey. As we move forward, we'll leverage feedback to
> address the billing issue some customers encountered during setup and share
> an update on Friday.

**Edit**

> Eighteen customers completed onboarding this week. Some hit a billing issue
> during setup; we'll address it and share an update on Friday.

The edit keeps the count, the problem, and the commitment. It removes the
celebratory framing that does not help the reader understand what happened.

### A routine project update

**Draft**

> Launch timing has changed.
>
> There is an important twist. Design review is complete, but security review
> is not.
>
> The cost lands on the implementation team. They cannot start the beta until
> security signs off.

**Edit**

> Design review is done, but security still needs to sign off before the
> implementation team can start the beta. I'll post the security status and a
> revised beta date tomorrow.

The edit opens with the actual update, joins the dependency to its consequence,
and keeps the commitment. It does not invent a cause for the delay.

### A personal email with an intentional voice

**Draft**

> anyway. needless to say, this feedback is coming from someone who won't be
> in the room, so weight accordingly. leveraging my absence, as it were.
>
> J

**Edit**

> anyway. this feedback is coming from someone who won't be in the room, so
> weight accordingly. leveraging my absence, as it were.
>
> J

Only the empty preamble goes. The lowercase opening, dry joke, and sign-off are
part of the writer's voice.

### A claim that needs evidence

**Draft**

> Every unclear message costs a day, and every vague decision costs a week.

**Edit**

> When a message is unclear, the team has to resolve it in writing, one round
> trip at a time.

The original time claims need evidence. The edit retains the supported
mechanism without presenting the durations as established facts.

## Install in Codex

Clone the repository into your Codex skills directory:

```bash
git clone https://github.com/zenzenzen/eloquent.git ~/.codex/skills/eloquent
```

It will be available to Codex on the next turn. Invoke it explicitly with
`$eloquent`, or let Codex select it for fitting prose work.

## Included tools and checks

`scripts/slop_scan.py` is an optional locator for candidate constructions. It
does not judge quality, detect authorship, or verify claims. Run the bundled
regression checks with:

```bash
python3 tests/run_tests.py
```

See [SKILL.md](SKILL.md) for the full editorial contract and
[tests/README.md](tests/README.md) for behavioral fixtures.
