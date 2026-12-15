---
name: eloquent
description: Edit and draft general prose that sounds natural, direct, and specific rather than formulaic or AI-generated. Use for emails, essays, blog posts, newsletters, narrative documents, and public-facing copy when the user asks to remove AI slop, cut filler, improve flow, make writing sound human, tighten a draft, or preserve a personal voice. Use for the reader-facing prose of a README or technical explainer when the requested edit concerns the audience, purpose, or voice. Use anti-slop-technical-writing for commands, API contracts, runbooks, error messages, and code comments.
metadata:
  revision: "2026-12-14.1"
  derivative-source: "revisions/2026-12-14/SKILL.before.md"
---
# Eloquent

Write or edit for the intended reader and the requested depth. Current instructions and accepted corrections come first; preserve the source meaning, facts, exact quotes, attributions, numbers, uncertainty, and commitments. Honor the supplied voice or style, including deliberate quirks. Do not invent support, strengthen a claim, or silently drop a central claim. Mark material gaps or conflicts rather than guessing.

Use the smallest sufficient edit. Leave clean copy alone. Cut a phrase only when the reader loses no meaning, emphasis, humor, or useful rhythm. Replace vague language with a concrete actor, action, or consequence only when the source supports it. If nothing substantive remains, say what facts are missing instead of filling the space.

Return the requested artifact. Add an editorial note only if asked, or to flag a consequential cut, correction, or unresolved gap outside a draft-only deliverable. Respect exact output constraints.

For a dedicated pattern audit, read [anti-patterns](references/anti-patterns.md). The optional `python3 /path/to/eloquent/scripts/slop_scan.py draft.md` locates patterns; hits are not defects or authorship evidence. For scene causality, character knowledge, or narrative force, read [narrative causality and voice](references/narrative-causality-and-voice.md); use Authorly for story and canon work.
