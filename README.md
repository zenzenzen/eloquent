# Eloquent

![Eloquent: Edit drafts without losing your voice.](.github/branding/banner.jpg)
Do you cringe at "Yes, you're absolutely right!" "load-bearing" "it's not X, it's Y"?
Me too. Haaaate it with a passion.

So I made Eloquent: a skill for Codex and Claude Code that edits and drafts prose to
sound like it was written for a real reader. It cuts formulaic rhetoric
without flattening the author's voice or quietly changing the facts.

Use it for emails, essays, newsletters, narrative documents, and public-facing
copy. It is not intended for technical documentation, API references, runbooks,
or code comments.

Start with [Using Eloquent](docs/using-eloquent.md) for prompts you can adapt to
your own draft. Read [Limits and evidence](docs/limits-and-evidence.md)
when a quote must be exact, a claim needs a source, or you’re deciding whether
to use the skill for a particular job.

## What it protects

- Facts, dates, numbers, quotations, hedges, and attributions.
- The writer's established voice, including deliberate fragments, lowercase
  openings, sign-offs, and idiosyncratic punctuation.
- A real contrast, question, joke, or cadence when it does work for the reader.

The skill uses a deletion test: remove a phrase, then keep it only if the
meaning, emphasis, or reader's understanding needs it.

## Try a voice review on a creative passage

For a story, memoir or personal essay, you can ask Eloquent to use the
[voice-preservation guide](revisions/2026-11-27.7/references/voice-texture.md)
with your draft. For example, “Give this a light edit. Show me two choices in
the original that you kept and what each does for the reader.” The guide follows
sound, stress, clause order, density and the timing of a detail or a reply.
It takes its evidence from the passage you supply.

The guide is an opt-in preview. The [trial record](revisions/2026-11-27.7/record.md)
explains why the November voice guide remains optional. The current
[revision record](revisions/2026-12-14/record.md) describes the shorter
default and its evaluation.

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

> The launch timing has changed. Design review is done. The implementation
> team can start the beta once security signs off.

The last sentence tells the implementation team what it is waiting for. Giving
the reader a date here would create a commitment the writer never made.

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

**Writer’s supporting note**

> The review log records one decision that went back to the team for
> clarification. It has no timestamps.

**Edit**

> The review log records one decision the team had to clarify.

**Note to the writer**

> I removed the day and week estimates. Do you have timing data for either?

## Install in Codex

Clone the repository into your Codex skills directory:

```bash
git clone https://github.com/zenzenzen/eloquent.git ~/.codex/skills/eloquent
```

It will be available to Codex on the next turn. Invoke it explicitly with
`$eloquent`, or let Codex select it for fitting prose work.

The clone installs the version on GitHub. To install the version in a local
checkout that includes the adapter, run `./adapters/install.sh --codex` from
that checkout. The installer backs up any existing copy.

## Install in Claude Code

From a checkout that includes the Claude adapter, run the installer at the
repository root:

```bash
./adapters/install.sh --claude
```

It renders `SKILL.md` with the Claude-only frontmatter and notes from
`adapters/claude/overlay.md` into `~/.claude/skills/eloquent`. On the next
turn, invoke it as `/eloquent`, optionally followed by a draft path, pasted
text, or an instruction, or let Claude Code select it for fitting prose work.
The installed copy is a snapshot: re-run the installer after pulling changes.

A plain clone or symlink at `~/.claude/skills/eloquent` also loads, but the
scan command then has no resolved path and the `/` menu shows no argument
hint. [adapters/README.md](adapters/README.md) explains the layout.

## Work on a shared rule or a derivative

Start with [the GEM intake order](AGENTS.md). A derivative skill can keep its own register or fiction guidance while reading a packaged dependency generated from this checkout. The [update workflow](docs/skill-updates.md) covers blind testing, selecting a revision, refreshing consumers and checking the resulting files.

## Included tools and checks

`scripts/slop_scan.py` is an optional locator for candidate constructions. It
does not judge quality, detect authorship, or verify claims. Run the bundled
regression checks with:

```bash
python3 tests/run_tests.py
```

They cover the scanner and, from a checkout, the Claude Code render: the
canonical `SKILL.md` stays harness-neutral, the Codex adapter stays in place,
and the rendered copy preserves the canonical text.

See [SKILL.md](SKILL.md) for the full editorial contract and
[tests/README.md](tests/README.md) for behavioral fixtures.
