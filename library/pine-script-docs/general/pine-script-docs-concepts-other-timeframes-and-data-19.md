---
title: "Other timeframes and data: Timeframes (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Timeframes (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-20.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Timeframes (cont. 6).

## Timeframes (cont. 6)

TipWhile scripts can use [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve limited intrabar data, we recommend using [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function for such requests in most cases. Instead of retrieving data for only a single LTF bar on each chart bar, it returns an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing the data for all available LTF bars in the chart bar. See the [​request.security_lower_tf() section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) below to learn more.

## Requestable data

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function is quite versatile, as it can retrieve values of any fundamental type ([int](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [float](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [bool](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [color](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), or [string](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)). It can also request the IDs of data structures and built-in or [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that reference fundamental types. The data this function requests depends on its expression parameter, which accepts any of the following arguments:
- [Built-in variables and function calls](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [Variables declared by the script](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [Tuples](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [Calls to user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [Chart points](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [Collections](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [User-defined types](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)

#### Built-in variables and functions

A frequent use case of [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) is requesting the output of a built-in variable or function/[method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) call from another symbol or timeframe.
