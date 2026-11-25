---
title: "Other timeframes and data: Requestable data (cont. 10)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requestable data (cont. 10)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-25.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requestable data (cont. 10).

## Requestable data (cont. 10)

Note that:
- We’ve offset the rank variable’s expression by one bar using the history-referencing operator [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) and included [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on) in the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call to ensure the values on realtime bars do not repaint after becoming historical bars. See the [Avoiding repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section for more information.
- The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call returns a tuple, so we use a tuple declaration to declare the requestedRank, crossOver, and crossUnder variables. To learn more about using tuples, see [this section](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of our User Manual’s [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page.

#### User-defined functions

[User-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) are custom functions written by users. They allow users to define sequences of operations associated with an identifier that scripts can conveniently call throughout their executions (e.g., myUDF()).

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can request the results of [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) whose scopes consist of any types outlined throughout this page’s [Requestable data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section.

## Requestable data (cont. 11)

For example, this script contains a user-defined weightedBB() function that calculates Bollinger Bands with the basis average weighted by a specified weight series. The function returns a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of custom band values. The script calls the weightedBB() as the expression argument in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve a [tuple](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of band values calculated on the specified timeframe and [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the results on the chart:
