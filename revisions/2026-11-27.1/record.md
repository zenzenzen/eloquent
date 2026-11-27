# November 27, 2026 · Returning the requested draft

In a self-run comparison on Claude Opus 5.5, three Eloquent drafts of a coffee article each appended an unrequested note and understated the article’s word count by 7–15%. The three unaided drafts returned just the article. The editor also observed repeated two-sentence contrasts and thresholds for when a reader should expect a result.

Revision .1 asked the drafter to return the piece itself and to count a draft before stating its length. It added examples to the editorial patterns, extended the scanner and added ten regression checks. Seven new positive controls failed against the previous scanner. All 53 checks passed after the change.

In a fresh three-sample run, notes and claimed lengths fell from three of three Eloquent drafts to zero. A recurring contrast appeared in two of three and a threshold expression in one of three. Only one session opened the patterns reference. Two of the three new drafts ended in a summary, compared with zero in the earlier Eloquent run. The author used one brief and attributed no general improvement to this small sample.

The [previous patterns](anti-patterns.before.md), [scanner](slop_scan.before.py) and [test runner](run_tests.before.py) preserve their historical bytes. The previous test guide remains in the archive under SHA-256 `79216ecfaa6b954f1980a1474f8ac5bdb43357f03d12ed94d1837845233ba544`. [Entry digests](../README.md#frozen-entries)
