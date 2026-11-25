---
title: "Other timeframes and data: ​request.security()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.security()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-17.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.security()​ (cont. 2).

## ​request.security()​ (cont. 2)

The timeframe value specifies the timeframe of the requested data. This parameter accepts “string” values in our [timeframe specification](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) format (e.g., a value of “1D” represents the daily timeframe). To request data from the same timeframe as the chart the script executes on, use the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) variable or an empty string.

The expression parameter of the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function determines the data it retrieves from the specified context. This versatile parameter accepts “series” values of [int](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [float](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [bool](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [color](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [string](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and [chart.point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) types. It can also accept [tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and the outputs of function and [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) calls. For more details on the data one can retrieve, see the [Requestable data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section below.

## ​request.security()​ (cont. 3)

NoticeIf a request.*() call uses the value from a [source input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) in its expression argument, and that input accesses a plotted series from another indicator, the request evaluates that series using the data for the chart’s symbol, and not the data for the specified symbol. This behavior occurs because request.*() functions cannot evaluate the scopes required by an external series. Therefore, some request.*() calls that use a symbol argument and request the value of a source input can return unintended results.

## Timeframes

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can request data from any available timeframe, regardless of the chart the script executes on. The timeframe of the data retrieved depends on the timeframe argument in the function call, which may represent a higher timeframe (e.g., using “1D” as the timeframe value while running the script on an intraday chart) or the chart’s timeframe (i.e., using [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) or an empty string as the timeframe argument).

Scripts can also request limited data from lower timeframes with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) (e.g., using “1” as the timeframe argument while running the script on a 60-minute chart). However, we don’t typically recommend using this function for LTF data requests. The [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function is more optimal for such cases.

#### Higher timeframes

Most use cases of [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) involve requesting data from a timeframe higher than or the same as the chart timeframe. For example, this script retrieves the [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2) price from a requested higherTimeframe. It [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the resulting series on the chart alongside the current chart’s [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2) for comparison:
