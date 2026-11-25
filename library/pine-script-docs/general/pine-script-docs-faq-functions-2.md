---
title: "Functions: How can I calculate values depending on variable lengths that reset on a condition? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Functions: How can I calculate values depending on variable lengths that reset on a condition? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-3.md
---

# Functions

> Source: https://www.tradingview.com/pine-script-docs/faq/functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Functions: How can I calculate values depending on variable lengths that reset on a condition? (cont. 1).

## How can I calculate values depending on variable lengths that reset on a condition? (cont. 1)

Here’s an example of how to use these principles for a practical purpose. The following example script calculates the highest and lowest price points since the start of a new day. We use [timeframe.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.change) to detect the start of a new day, which is our condition. The [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) function calculates the number of bars that elapsed since this condition was last met. The script passes this number, or “lookback”, to the [ta.lowest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.lowest) and [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) functions, which determine the highest and lowest points since the start of the new day:

```
//@version=6
indicator("Highest/lowest since new day", "", true)

// Identify the start of a new day and calculate the number of bars since then.
bool newDay  = timeframe.change("D")
int lookback = nz(ta.barssince(newDay)) + 1

// Calculate the highest and lowest point since the new day began.
float lowestSinceNewDay  = ta.lowest(lookback)
float highestSinceNewDay = ta.highest(lookback)

// Plot the high/low level since the start of a new day.
plot(lowestSinceNewDay, "High today", color.orange)
plot(highestSinceNewDay, "Low today", color.aqua)
// Change the background color to indicate the start of a new day.
bgcolor(newDay ? color.new(color.gray, 80) : na)
// Display the varying lookback period in Data Window.
plot(lookback, "Lookback", display = display.data_window)
```

## How can I calculate values depending on variable lengths that reset on a condition? (cont. 2)

NoticeIf a script uses a dynamic value as the argument for a built-in function parameter that defines a lookback length, such as the length parameter of [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma), an error can occur if the value increases unpredictably. This behavior is most common on realtime bars, but it can also happen on historical bars in some cases. Refer to the section [The requested historical offset (X) is beyond the historical buffer’s limit (Y)](https://www.tradingview.com/pine-script-docs/error-messages/#the-requested-historical-offset-x-is-beyond-the-historical-buffers-limit-y) in the [Error messages](https://www.tradingview.com/pine-script-docs/error-messages/) page for more information about the error and its causes.

## How can I round a number to x increments?

Rounding numbers to specific increments is useful for tasks like calculating levels for grid trading, dealing with fractional shares, or aligning trading parameters to specific pip values.

In this example, the roundToIncrement() function accepts a value and an increment as parameters. It divides the value by the increment, rounds the result, then multiplies it by the increment to give the rounded value. To demonstrate the function, the closing price is rounded to the nearest increment defined in the user menu:

```
//@version=6
indicator("Round to x increment demo", overlay = true)

float incrementInput = input.float(0.75, "Increment", step = 0.25)

// @function                Rounds a value to the nearest multiple of a specified increment.
// @param value             The value to round.
// @param increment         The increment to round the value to.
// @returns                 The rounded value.
roundToIncrement(value, increment) =>
    math.round(value / increment) * increment

plot(series = roundToIncrement(close, incrementInput), color = chart.fg_color)
```
