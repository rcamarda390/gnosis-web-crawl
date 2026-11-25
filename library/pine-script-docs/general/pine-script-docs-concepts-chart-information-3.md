---
title: "Chart information: Prices and volume (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Prices and volume (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-4.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Prices and volume (cont. 3).

## Prices and volume (cont. 3)

All of these price and volume variables are of the “series float” [qualified type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), because they store floating-point values that can vary from bar to bar. Scripts can use the [ [] history-referencing operator](/pine-script-docs/language/operators/#-history-referencing-operator) to retrieve the past values of these variables from previous bars. For example, the expression close[1] retrieves the previous bar’s closing price. Multiple [built-in functions](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) also access past values internally. For instance, the expression ta.change(ohlc4, 20) is equivalent to ohlc4 - ohlc4[20]; both expressions calculate the difference between the current [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4) value and the value from 20 bars back.

The following example uses the prices and volume of current and previous bars on the chart to calculate a condition for a dynamic background color. The script colors the chart’s background green only if the current values of the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variables are greater than the previous values, and the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value is greater than its 10-bar moving average. The script also plots the moving average for visual reference:

## Prices and volume (cont. 4)

```
//@version=6
indicator("Price and volume variables demo", overlay = true, behind_chart = false)

//@variable The 10-bar moving average of the `close` series.
float ma = ta.sma(close, 10)

//@variable Is `true` if the current volume is greater than the previous bar's volume, and `false` otherwise.
bool risingVolume = volume > volume[1]
//@variable Is `true` if the current price is greater than the closing price of the previous bar, and `false` otherwise.
bool risingPrice = close > close[1]
//@variable Is `true` if the current price is above the current `ma` value, and `false` otherwise.
bool closeAboveMA = close > ma

// Plot the `ma` series on the chart.
plot(ma, "10-bar MA", linewidth = 3)
// Highlight the background in green when all three conditions are true.
bgcolor(risingVolume and risingPrice and closeAboveMA ? #4caf5080 : na, title = "Condition highlight")

```

## Chart timeframe

Scripts can retrieve the timeframe of the current chart by using the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) or [timeframe.main_period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.main_period) variable. Both variables hold a “simple string” value representing the analyzed timeframe:
- The value of the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) variable represents the timeframe of a specific context. If used outside the expression argument of a request.*() call, the value represents the chart’s timeframe, or the script’s main timeframe if the script is an indicator whose declaration statement includes a timeframe argument. When used in the expression argument of a request.*() call, the value represents the timeframe of the requested dataset.
- The value of the [timeframe.main_period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.main_period) variable always represents the chart’s timeframe or the script’s main timeframe, even if the script uses it inside a request.*() call. This behavior is often useful for [nested requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) that require information from the chart’s timeframe in their logic.
