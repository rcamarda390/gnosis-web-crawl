---
title: "pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-8.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 6).

## Other possible error sources and their fixes (cont. 6)

To limit the starting point of a strategy, a simple and effective approach is to use a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) that activates the strategy’s [order placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) only when the bar’s opening or closing time comes after a specified date.

See the [How do I filter trades by a date or time range?](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) portion of our [Strategies FAQ page](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) for an example of this technique.

[

Previous

#### CW10003](/pine-script-docs/errors/CW10003)[

Next

#### RE10143](/pine-script-docs/errors/RE10143)

## On this page[

- Memory limits exceeded](#memory-limits-exceeded)[
- Requesting collections and other objects with request.*() calls](#requesting-collections-and-other-objects-with-request-calls)[
- How do I fix this?](#how-do-i-fix-this)[
- Return the last state only](#return-the-last-state-only)[
- Return IDs on some bars](#return-ids-on-some-bars)[
- Return calculated results](#return-calculated-results)[
- Other possible error sources and their fixes](#other-possible-error-sources-and-their-fixes)[
- Minimize request.*() calls](#minimize-request-calls)[
- Use max_bars_back only when necessary](#use-max_bars_back-only-when-necessary)[
- Minimize historical buffer calculations](#minimize-historical-buffer-calculations)[
- Reduce drawing updates for tables](#reduce-drawing-updates-for-tables)[
- Do not update drawings on historical bars](#do-not-update-drawings-on-historical-bars)[
- Minimize the total drawings stored for a chart](#minimize-the-total-drawings-stored-for-a-chart)[
- Filter dates in strategies](#filter-dates-in-strategies)
