# Using Eloquent

Start your request with `$eloquent` in Codex or `/eloquent` in Claude Code. Paste your draft or notes after the request. If the assistant can read the file, you can give its path instead. [Install in Codex](../README.md#install-in-codex) · [Install in Claude Code](../README.md#install-in-claude-code)

## Explain why someone would use a tool

For the opening of a README, give Eloquent a reader and a task the tool helps them finish. For example, “$eloquent Rewrite the first paragraph for a librarian importing a catalog. The tool lists the rows that need corrections before import. Keep the command examples exact.” Use the technical-writing workflow to check command behavior against the implementation.

## Give a draft a light edit

Suppose you’re writing to other volunteers before a show. Here’s a fictional draft.

> Just a quick note to let you know that the doors open at six. Bring a doorstop if you have one. Last week I used my shoe. I’d like to wear both this time.

**Prompt**

> $eloquent Give this volunteer email a light edit. Keep the joke. Return only the email.

**One possible edit**

> The doors open at six. Bring a doorstop if you have one. Last week I used my shoe. I’d like to wear both this time.

The opening gets the time to people sooner. “If you have one” makes the doorstop a favor, and the last line gives the writer a reason for asking. Both earn their space.

You can set the depth in everyday language. For a last pass, try “Proofread for typos only. Return only the text.” An already clean draft can come back word for word. For a deeper edit, tell Eloquent where the reader gets stuck. “This email asks people to vote, but the question is buried in the third paragraph. Move it up and keep the two options and the deadline exact.”

## Draft from notes

Give Eloquent the audience, what they need to know or do, and the facts it can use. Here’s a prompt you can try as written.

> $eloquent Write a short email to the people who signed up for Saturday’s book swap. We’ve moved it indoors to the library meeting room. It still starts at ten. People can come even if they have no books to trade. Make it friendly. Return only the email body.

If the notes include a claim you’re still checking, say how you want it handled. For example, “Our count was 38 visitors. The draft says attendance doubled. Keep the count and ask me for the figure from the previous event before using the comparison.” When you want editorial questions, ask for them below the draft so you can copy the finished text separately.

## Keep a passage in your voice

Give the editor enough of the passage to hear how it moves. If you supply a second piece as a voice sample, label it so the editor knows which text to change. You can also point to a choice that matters to you. “The narrator takes a whole paragraph to admit she lost the key. Keep us waiting that long.”

For a closer look at a memoir, essay or story, attach the [optional voice guide](../revisions/2026-11-27.7/references/voice-texture.md) alongside your passage and try this prompt.

> $eloquent Use the attached voice guide to lightly edit this passage. Then quote two short phrases from my original exactly and tell me what I’d lose if I cut them.

Read those phrases beside your original, including their punctuation. Read the edited passage aloud to hear whether a pause, a joke or a reply still lands where you meant it to. The guide is a preview. The [trial record](../revisions/2026-11-27.7/record.md) explains why it remains optional. For what the editing and drafting tests establish, see [Limits and evidence](limits-and-evidence.md).
