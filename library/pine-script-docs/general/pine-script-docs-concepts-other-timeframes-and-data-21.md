---
title: "Other timeframes and data: Requestable data (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requestable data (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-22.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requestable data (cont. 3).

## Requestable data (cont. 3)

Note that:
- The script calculates the ribbon’s higher timeframes by multiplying the chart’s [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) value by 2, 3, and 4, then converting each result into a [valid timeframe string](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) using [timeframe.from_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.from_seconds).
- Instead of calling [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) within each [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call, one could use the chartAvg variable as the expression in each call to achieve the same result. See the [next section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) for more information.
- On realtime bars, this script also tracks unconfirmed SMA values from each higher timeframe. See the [Historical and realtime behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section to learn more.

#### Declared variables

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function’s expression parameter can accept declared variables that are accessible to the scope from which the function call executes. When using a declared variable as the expression argument, the function call duplicates all preceding code that determines the assigned value or reference. This duplication allows the function to evaluate necessary calculations and logic in the requested context without affecting the original variable.

For instance, this line of code declares a priceReturn variable that holds the current bar’s arithmetic price return:

```
float priceReturn = (close - close[1]) / close[1]
```

## Requestable data (cont. 4)

We can evaluate the priceReturn variable’s calculations in another context by using it as the expression in a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call. The call below duplicates the variable’s calculation and evaluates it across the data from another symbol, returning a separate series adapted to the chart’s time axis:

```
float requestedReturn = request.security(symbol, timeframe.period, priceReturn)
```

This example script compares the price returns of the current chart’s symbol and a user-specified symbol. It calculates the value of the priceReturn variable, then uses that variable as the expression in a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call to evaluate the calculation on the input symbol’s data. After the request, the script calculates the correlation between the priceReturn and requestedReturn series using [ta.correlation()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.correlation) and plots the result on the chart:
