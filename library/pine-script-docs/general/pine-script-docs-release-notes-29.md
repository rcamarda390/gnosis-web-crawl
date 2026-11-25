---
title: "Release notes: June 2022 (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: June 2022 (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-30.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: June 2022 (cont. 1).

## June 2022 (cont. 1)

New overloaded versions of the [strategy.close()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.close) and [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.close_all) functions with the immediately parameter. When immediately is set to true, the closing order will be executed on the tick where it has been placed, ignoring the strategy parameters that restrict the order execution to the open of the next bar.

New built-in functions were added:
- [timeframe.change()](https://www.tradingview.com/pine-script-reference/v5/#fun_timeframe.change) - Returns true on the first bar of a new timeframe, false otherwise.
- [ta.pivot_point_levels()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta.pivot_point_levels) - Returns a float array with numerical values representing 11 pivot point levels: [P, R1, S1, R2, S2, R3, S3, R4, S4, R5, S5]. Levels absent from the specified type return na values.

## June 2022 (cont. 2)

New built-in variables were added:
- [session.isfirstbar](https://www.tradingview.com/pine-script-reference/v5/#var_session.isfirstbar) - returns true if the current bar is the first bar of the day's session, false otherwise.
- [session.islastbar](https://www.tradingview.com/pine-script-reference/v5/#var_session.islastbar) - returns true if the current bar is the last bar of the day's session, false otherwise.
- [session.isfirstbar_regular](https://www.tradingview.com/pine-script-reference/v5/#var_session.isfirstbar_regular) - returns true on the first regular session bar of the day, false otherwise.
- [session.islastbar_regular](https://www.tradingview.com/pine-script-reference/v5/#var_session.islastbar_regular) - returns true on the last regular session bar of the day, false otherwise.
- [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v5/#var_chart.left_visible_bar_time) - returns the time of the leftmost bar currently visible on the chart.
- [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v5/#var_chart.right_visible_bar_time) - returns the time of the rightmost bar currently visible on the chart.

## May 2022

Support for [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) has been added to the [request.security()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security) function.

The historical states of [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) can now be referenced with the [ [] ](https://www.tradingview.com/pine-script-reference/v5/#op_%5B%5D) operator. In the example below, we reference the historical state of a matrix 10 bars ago:

```
//@version=5
indicator("matrix.new<float> example")
m = matrix.new<float>(1, 1, close)
float x = na
if bar_index > 10
    x := matrix.get(m[10], 0, 0)
plot(x)
plot(close)
```

The [ta.change()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta.change) function now can take values of [int](https://www.tradingview.com/pine-script-reference/v5/#type_int) and [bool](https://www.tradingview.com/pine-script-reference/v5/#type_bool) types as its source parameter and return the difference in the respective type.

New built-in variables were added:
- [chart.bg_color](https://www.tradingview.com/pine-script-reference/v5/#var_chart.bg_color) - Returns the color of the chart's background from the "Chart settings/Appearance/Background" field.
- [chart.fg_color](https://www.tradingview.com/pine-script-reference/v5/#var_chart.fg_color) - Returns a color providing optimal contrast with [chart.bg_color](https://www.tradingview.com/pine-script-reference/v5/#var_chart.bg_color).
- [chart.is_standard](https://www.tradingview.com/pine-script-reference/v5/#var_chart.is_standard) - Returns true if the chart type is bars, candles, hollow candles, line, area or baseline, false otherwise.
- [currency.USDT](https://www.tradingview.com/pine-script-reference/v5/#const_currency.USDT) - A constant for the Tether currency code.
