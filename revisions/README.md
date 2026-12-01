# Eloquent revision history

The November experiments used the canonical entry `2026-11-27.3` as their baseline. The [current public entry](../SKILL.md) uses the editorial instructions from `2026-11-27.3-public.1`. Edition [`.3-public.2`](2026-12-01/record.md) updates the catalog description for reader-facing technical prose. The trial counts below describe the original participants. They do not measure the public edition.

| Date and revision | Change or decision |
| --- | --- |
| [October 22, 2026 · .1](2026-10-22.1/record.md) | Added guidance on narrative continuity and voice. The author exercised eight cases in a self-review. |
| [November 27, 2026 · .1](2026-11-27.1/record.md) | Asked the drafter to return the piece without an unsolicited note. |
| [November 27 · .2](2026-11-27.2/record.md) | Made reading the editorial patterns an explicit drafting step. |
| [November 27 · .3](2026-11-27.3/record.md) | Clarified the instruction about reporting a draft’s length and narrowed the scanner’s patterns. This became the baseline for the four later trials. |
| [November 27 · .4](2026-11-27.4/record.md) | Kept more evidence locators. The candidate missed the required gain on unsupported claims. Retained .3. |
| [November 27 · .5](2026-11-27.5/record.md) | Both versions passed all four creative edits. The candidate changed a reader’s choice in a notice. Retained .3. |
| [November 27 · .6](2026-11-27.6/record.md) | Both controls passed. One judge found that a rearrangement weakened the timing of a reply. Retained .3. |
| [November 27 · .7](2026-11-27.7/record.md) | Both versions passed the voice criteria. The candidate changed the capitalization inside a quotation. Retained .3 and made the [experimental guide](2026-11-27.7/references/voice-texture.md) available on request. |

## Frozen entries

Each digest identifies the original instruction file by its SHA-256. The October precursor is included in full. Later entries refer to private source material and remain in the original archive. A reader with a copy can check its digest against the table. Public decision notes summarize the experiments without reproducing the source passages or run logs.

| Entry | SHA-256 |
| --- | --- |
| [Before October 22](2026-10-22.1/SKILL.before.md) | `9137098d0dab6de0b38e6836f9f5defe513f70a2ec8ea7bcfb447cc54ffbd3ef` |
| October 22 .1 | `b32584f9cdc4ce6748c020d6081495c19837ec6f823eeba4ea54093f97189db3` |
| November 27 .1 | `a961eb35721ade9db5d123c9d550e1e99a6447d8ac200a97a75628f48eadb1dc` |
| November 27 .2 | `e4aab3fab4b45f08bc7f64cd0427627a46963d8942a36b0f02ec537be7535a0f` |
| November 27 .3 | `b6d8161a34773eab46cfc0c799532052f63e02ecdabe859121374f96a5a6274e` |
| November 27 .4 | `92371073ce419d31dfee16b5ba130f595f42ec61efbc035776e6d7f0ab310520` |
| November 27 .5 | `f0852735177f3ae972fc09a08ac0085f1a0288a9467dd56bfde472ea7ebd1e8d` |
| November 27 .6 | `f95d8a5e2e63a56149bdbebd94acd2ed7fe7113eecd61b4be2326dadcd9474af` |
| November 27 .7 | `8d9c8a7afb83ff6891b51fcd0f96e4148c9dd177ee6211283d3445e51b6a8a3c` |

Files named `*.before.*` preserve the bytes saved before the revision named by their directory. The Python files document the scanner and test code at the time. To run the current checks, use the [test instructions](../tests/README.md).
