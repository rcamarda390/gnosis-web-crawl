---
title: "Debugging: Custom code filters"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Custom code filters."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-9.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Custom code filters.

## Custom code filters

If the filtering options in the Pine Logs pane are not sufficient, programmers can control specific log.*() calls using [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) and conditional logic.

The script below calculates an RMA of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices and creates a compound condition from four distinct individual conditions. It plots the RMA on the chart and highlights the background when the compoundCondition value is true. For debugging, the script uses [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) to display a formatted string representing the close and rma values, the values of all the “bool” variables that form the compound condition, and the final compoundCondition value.

The filterLogsInput, logStartInput, and logEndInput variables define a custom time filter for generating logs. When filterLogsInput is true, the script uses the [time inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) assigned to logStartInput and logEndInput to filter the [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) calls, allowing a new log only when the bar’s [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) is within the specified range:

## Custom code filters (cont. 1)

```
//@version=6
indicator("Custom code filters demo", overlay = true)

//@variable The length for moving average calculations.
int lengthInput = input.int(20, "Length", 2)

//@variable If `true`, only allows logs within the input time range.
bool filterLogsInput = input.bool(true, "Only log in time range", group = "Log filter")
//@variable The starting time for logs if `filterLogsInput` is `true`.
int logStartInput = input.time(0, "Start time", group = "Log filter", confirm = true)
//@variable The ending time for logs if `filterLogsInput` is `true`.
int logEndInput = input.time(0, "End time", group = "Log filter", confirm = true)

//@variable The RMA of `close` prices.
float rma = ta.rma(close, lengthInput)

//@variable Is `true` when `close` exceeds the `rma`.
bool priceBelow = close <= rma
//@variable Is `true` when the current `close` is greater than the max of the previous `hl2` and `close`.
bool priceRising = close > math.max(hl2[1], close[1])
//@variable Is `true` when the `rma` is positively accelerating.
bool rmaAccelerating = rma - 2.0 * rma[1] + rma[2] > 0.0
//@variable Is `true` when the difference between `rma` and `close` exceeds 2 times the current ATR.
bool closeAtThreshold = rma - close > ta.atr(lengthInput) * 2.0
//@variable Is `true` when all the above conditions occur.
bool compoundCondition = priceBelow and priceRising and rmaAccelerating and closeAtThreshold

// Plot the `rma`.
plot(rma, "RMA", color.teal, 3)
// Highlight the chart background when the `compoundCondition` occurs.
bgcolor(compoundCondition ? color.new(color.aqua, 80) : na, title = "Compound condition highlight")

//@variable If `filterLogsInput` is `true`, is only `true` in the input time range. Otherwise, always `true`.
bool showLog = filterLogsInput ? time >= logStartInput and time <= logEndInput : true

// Log results for a confirmed bar when `showLog` is `true`.
if barstate.isconfirmed and showLog
    log.info(
        "\nclose:             {0,number,#.#####}" +
        "\nrma:               {1,number,#.#####}" +
        "\npriceBelow:        {2}" +
        "\npriceRising:       {3}" +
        "\nrmaAccelerating:   {4}" +
        "\ncloseAtThreshold:  {5}" +
        "\n" +
        "\ncompoundCondition: {6}",
        close, rma, priceBelow, priceRising, rmaAccelerating, closeAtThreshold, compoundCondition
    )
```
