---
title: "Other data and timeframes: How do I define a higher timeframe that is a multiple of the chart timeframe?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other data and timeframes: How do I define a higher timeframe that is a multiple of the chart timeframe?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-7.md
---

# Other data and timeframes

> Source: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other data and timeframes: How do I define a higher timeframe that is a multiple of the chart timeframe?.

## How do I define a higher timeframe that is a multiple of the chart timeframe?

This example script uses the [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) and [timeframe.from_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.from_seconds) functions to calculate a higher timeframe that is a fixed multiple of the chart’s current timeframe. Using the input for the multiplier, the user can define the ratio between the chart’s timeframe and the higher timeframe. The script then calculates the [Relative Strength Index](https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/) (RSI) for both the chart’s timeframe and the higher timeframe, plotting both in a separate pane for comparison. We display the calculated higher timeframe string in a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) on the main chart pane by using force_overlay:

```
//@version=6
indicator("Multiple of current TF", overlay = false)

// Provide an input to specify the multiple to apply to the chart's timeframe.
float tfMult = input.float(4, minval = 1)

// Get multiple of current timeframe.
string targetTfString = timeframe.from_seconds(int(timeframe.in_seconds() * tfMult))
// Create RSI from the current timeframe.
float myRsi = ta.rsi(close, 14)
plot(myRsi, "Current TF RSI", color = color.silver)
// Non-repainting HTF RSI.
float myRsiHtf = request.security(syminfo.tickerid, targetTfString, myRsi[1], lookahead = barmerge.lookahead_on)
plot(myRsiHtf, "Non-repainting HTF RSI", color = color.green)

// Display the calculated timeframe at the top right of the main chart pane.
if barstate.islastconfirmedhistory
    var table displayTable = table.new(position.top_right, 1, 1, color.new(color.yellow, 70), color.gray, 1, color.gray, 1, force_overlay = true)
    table.cell(displayTable, 0, 0, str.format("Target TF (string): {0}", targetTfString), text_color = chart.fg_color)
```

## How can I plot a moving average only when the chart’s timeframe is 1D or higher?

To plot a moving average on a chart only if it has a timeframe of daily (“1D”) or higher, scripts can use the [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) function to convert the chart’s current timeframe into seconds. Since a day consists of 86400 seconds, any timeframe equal to or exceeding this value corresponds to a daily or longer duration.

The example script below calculates and plots a [Simple Moving Average](https://www.tradingview.com/support/solutions/43000696841-simple-moving-average/) (SMA) of the closing prices over the last 200 bars. The script uses a [ternary operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) to return the moving average on timeframes of 1D or greater, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if the timeframe is shorter than one day. Because [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls cannot be in a local scope, scripts cannot conditionally call this function. Passing an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value as the series argument is an effective way to not plot anything. Note that plotting an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value does count towards the script’s [plot limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md).

```
//@version=6
indicator("Timeframe-dependent MA", overlay = true)
bool tfIsDailyOrGreater = timeframe.in_seconds() >= 86400
float ma = ta.sma(close, 200)
plot(tfIsDailyOrGreater ? ma : na, "MA", color.aqua)
```
