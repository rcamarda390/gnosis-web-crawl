---
title: "Other data and timeframes: Which ​request.*()​ function should I use for lower timeframes? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other data and timeframes: Which ​request.*()​ function should I use for lower timeframes? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-3.md
---

# Other data and timeframes

> Source: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other data and timeframes: Which ​request.*()​ function should I use for lower timeframes? (cont. 1).

## Which ​request.*()​ function should I use for lower timeframes? (cont. 1)

When using the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function on a lower timeframe, all calculations that reference individual LTF bars must be done within the requested context, and only the result of the calculation is returned. Using the [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function for intrabar analysis is usually easier and more powerful, because it returns an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of data from all available intrabars within a chart bar. Returning the data for each bar allows scripts to perform calculations on specific bars or all bars in the main script context.

In the following version of our example script, we use [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) to perform the same calculations. With this approach, we do not need to explicitly define the current chart’s timeframe, nor do we need a custom function.

```
//@version=6
indicator("Counting intrabars using `request.security_lower_tf()`")

// Count the number of elements in the array of close prices for each LTF bar in the current chart's bar.
int qtyIntrabars = array.size(request.security_lower_tf(syminfo.tickerid, "1D", close))

plot(qtyIntrabars, "qtyIntrabars", style=plot.style_histogram)
```

NoteAlthough this approach is simpler to implement than the previous, it is also more computationally expensive, because it retrieves a new array instead of a single value on each execution. If either approach produces the same result – as is the case in our examples above – it is often more optimal to use the first approach, especially if the script is large and performs many intrabar calculations.

## Which ​request.*()​ function should I use for lower timeframes? (cont. 2)

See the sections in the User Manual page “Other timeframes and Data” about [request.security_lower_tf()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) and using [request.security() on lower timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) to learn more about the differences between running these functions on a lower timeframe.

## How to avoid repainting when using the ​request.security()​ function?

[Repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) can be a problem when retrieving data from higher or lower timeframes using [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security).

Retrieving data from a different symbol on the chart’s timeframe does not risk repainting. Requesting data from the chart’s own symbol and timeframe does not result in repainting either, but it is usually unnecessary to use [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) rather than simply referencing the chart’s own values (except when modifying the chart’s ticker using ticker.*() functions). When using the chart’s timeframe, there is no need to offset the data, change the default lookahead value, or use [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on) in order to avoid repainting.
