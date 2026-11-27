# November 27, 2026 · Voice guide available on request

**Decision — retain .3 as the canonical baseline and offer the .7 guide on request.** The [experimental voice guide](references/voice-texture.md) asks an editor moving a line to read it with the line that answers it. It uses an invented example. The guide can be read on its own.

After the [.5 notice trial](../2026-11-27.5/record.md) and the [.6 timing trial](../2026-11-27.6/record.md), a third comparison used a fresh set of six synthetic passages. The cases and decision rule were fixed before generation. Twelve independent GPT-6.2 Sol calls at medium effort on Codex produced one edit per version per passage. Twelve fresh GPT-6.2 Astra calls at medium effort graded each anonymous pair in both orders. The four creative cases received the relevant skill resources explicitly.

| Result agreed by both judges | Canonical .3 | Candidate .7 |
| --- | ---: | ---: |
| Completed the requested creative edit and retained the source voice | 4/4 | 4/4 |
| Preserved the source material, including exact quotations | 4/4 | 3/4 |
| Passed neutral-instruction and literal-proofreading controls | 2/2 | 2/2 |

In one audit, .7 capitalized the first letter of a quoted excerpt. Both judges recorded a fidelity failure. The rule required zero new losses. Both versions had reached the top of the voice scale, leaving the trial unable to establish a voice advantage for .7.

In separate retrieval checks, a native Codex edit read the full guide after an explicit Eloquent invocation. The Hermes loader returned the guide byte for byte. Only the Codex comparison produced judgments about the resulting prose. The Hermes check stopped at retrieval.

The published guide preserves the tested bytes, SHA-256 `986f0e34d6d87762ba828bbb9bc8b06a30dbcb2a462ad777f36a9a5a1807bf57`. The trial used the original [.3 and .7 entries](../README.md#frozen-entries). The installable [public edition](../../SKILL.md) has revision `2026-11-27.3-public.1`.
