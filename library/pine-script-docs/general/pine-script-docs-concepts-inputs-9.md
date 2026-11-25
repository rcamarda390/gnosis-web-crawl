---
title: "Inputs: Timeframe input"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Timeframe input."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-10.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Timeframe input.

## Timeframe input

The [input.timeframe()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.timeframe) function creates a dropdown input containing timeframe choices. It returns a “string” value representing the selected timeframe in our [specification format](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md), which scripts can use in request.*() calls to retrieve data from user-selected timeframes.

The following script uses [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) on each bar to fetch the value of a [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) call from a user-specified higher timeframe, then plots the result on the chart:

```
//@version=6
indicator("Timeframe input demo", "MA", true)

//@variable The timeframe of the requested data.
string tfInput = input.timeframe("1D", "Timeframe")

// Get the typical number of seconds in the chart's timeframe and the `tfInput` timeframe.
int chartSeconds = timeframe.in_seconds()
int tfSeconds    = timeframe.in_seconds(tfInput)
// Raise an error if the `tfInput` is a lower timeframe.
if tfSeconds < chartSeconds
    runtime.error("The 'Timeframe' input must represent a timeframe higher than or equal to the chart's.")

//@variable The offset of the requested expression. 1 when `tfInput` is a higher timeframe, 0 otherwise.
int offset = chartSeconds == tfSeconds ? 0 : 1
//@variable The 20-bar SMA of `close` prices for the current symbol from the `tfInput` timeframe.
float maHTF = request.security(syminfo.tickerid, tfInput, ta.sma(close, 20)[offset], lookahead = barmerge.lookahead_on)

// Plot the `maHTF` value.
plot(maHTF, "MA", color.aqua)
```

## Timeframe input (cont. 1)

Note that:
- By default, the [input.timeframe()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.timeframe) call’s dropdown contains options for the chart’s timeframe and all timeframes listed in the chart’s “Time interval” menu. To restrict the available options to specific preset timeframes, pass a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of timeframe strings to the function’s options parameter.
- This script calls [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) to raise a custom runtime error if the [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) value for the tfInput timeframe is less than the number of seconds in the main timeframe, preventing it from requesting lower-timeframe data. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page to learn more.
- The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call uses [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on) as its lookahead argument, and it offsets the expression argument by one bar when the tfInput represents a higher timeframe to [avoid repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md).
