---
title: "Other timeframes and data: Intrabar data arrays (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Intrabar data arrays (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-32.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Intrabar data arrays (cont. 2).

## Intrabar data arrays (cont. 2)

Note that:
- The [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) based on intrabar data may not appear on all available chart bars, as [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) can only access up to the most recent 200,000 intrabars available from the requested context. When executing this function on a chart bar that doesn’t have accessible intrabar data, it will return an empty array.
- The number of intrabars per chart bar may vary depending on the data available from the context and the chart the script executes on. For example, a provider’s 1-minute data feed may not include data for every minute within the 60-minute timeframe due to a lack of trading activity over some 1-minute intervals. To check the number of intrabars retrieved for a chart bar, one can use [array.size()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.size) on the resulting [array](https://www.tradingview.com/pine-script-reference/v6/#type_array).
- If the lowerTimeframe value is greater than the chart’s timeframe, the script will raise a runtime error, as we have not supplied an ignore_invalid_timeframe argument in the [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) call.

## Tuples of intrabar data

When passing a tuple or a function call that returns a tuple as the expression argument in [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf), the result is a tuple of [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) with [type templates](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) corresponding to the types within the argument. For example, using a [float, string, color] tuple as the expression will result in [array<float>, array<string>, array<color>] data returned by the function. Using a tuple expression allows a script to fetch the IDs of several [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) containing intrabar data with a single [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function call.

NoteThe combined size of all tuples returned by request.*() calls in a script cannot exceed 127 elements. See the [Tuple element limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page for more information.

## Tuples of intrabar data (cont. 1)

The following example requests OHLC data from a lower timeframe and visualizes the current bar’s intrabars on the chart using [lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md). The script calls [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) with the [open, high, low, close] tuple as its expression to retrieve a tuple of [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) representing OHLC information from a calculated lowerTimeframe. It then uses a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to set line coordinates with the retrieved data and current bar indices to display the results next to the current chart bar, providing a “magnified view” of the price movement within the latest candle. It also draws a [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) around the [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) to indicate the chart region occupied by intrabar drawings:
