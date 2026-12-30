---
layout: default
title: Papers
nav_order: 9
permalink: /papers/
---

# Papers

Longer pieces, written as papers rather than reference pages.  Each one
takes a single problem that comes up in many languages, states it
independently of Rebol, and then shows Revolt's answer and how it fits
with the rest of the design.  The documentation pages say *what* Revolt
does; these say *why* it should work that way, for readers who know
other languages.

| Paper | What it covers |
|---|---|
| [Isotopes: Out-of-Band Signals That LIFT to First-Class Values](/assets/papers/isotopes.pdf) (PDF, draft) | The foundation the rest of Revolt rests on.  Languages carry signals such as "nothing here", "this failed" and "splice these" either on a separate channel (exceptions, extra return values), which doesn't compose with generic code, or as in-band sentinels, which leak into data.  Isotopes are a third way, out-of-band signaling in the telephone engineers' sense: signals are antiform states of existing types, which travel with values but can't be stored in lists, and one exact operation, LIFT, turns any of them into ordinary data and back.  Covers the ladder and its laws, the three storage classes, how gaps in LIFT's image make room for errors as values, and comparisons with Option types, sentinels, NSNull and multiple values. |
| [Ghost Busting: Safe Vanishing Through Value Isotopes](/assets/papers/ghost-busting.pdf) (PDF, draft) | How expressions such as comments, assertions and logging can leave no trace in a sequence without the "nothing" value vanishing by accident, as Perl's empty list does.  Covers isotopes, light and heavy voids, why the right to vanish belongs to the function rather than the value, the discarded-result rule, and how the usermode PARSE gets the same behavior for its own rules. |

Every example in a paper was run against the interpreter when the paper
was last revised.  Where a paper and the documentation disagree, the
documentation's tested examples are the better guide.

## Building

The papers are written in HTML with a print stylesheet, in `papers/` at
the top of the site repository, and printed to PDF with Edge or Chrome:

```text
python tools/build-papers.py
```

The PDFs in `docs/assets/papers/` are committed, so building the site
doesn't need a browser.
