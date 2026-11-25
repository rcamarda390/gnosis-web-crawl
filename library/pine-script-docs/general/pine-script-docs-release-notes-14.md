---
title: "Release notes: May 2025"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: May 2025."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-15.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: May 2025.

## May 2025

The [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) variable and the [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) function have improved behavior on [tick charts](https://www.tradingview.com/support/solutions/43000709225/) and price-based charts ([Renko](https://www.tradingview.com/support/solutions/43000502284/), [line break](https://www.tradingview.com/support/solutions/43000502273/), [Kagi](https://www.tradingview.com/support/solutions/43000502272/), [point & figure](https://www.tradingview.com/support/solutions/43000502276/), and [range](https://www.tradingview.com/support/solutions/43000474007/)). On chart types that are not time-based, the closing time of the open realtime bar is knowable only after the bar closes. Therefore, the value of [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) is always [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for that bar.

Previously, it was impossible to use expressions such as time_close[1] or time_close("", 1) to retrieve the closing timestamp of an elapsed realtime bar on these chart types. These expressions always returned [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) when they referenced a realtime bar, because the bar’s timestamp was not saved after the closing tick.

## May 2025 (cont. 1)

With this new update, the closing timestamp of a realtime bar on tick charts or price-based charts is always available immediately after the bar closes. Now, scripts can use [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) with the [] [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or call [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) with a positive bars_back argument to retrieve the closing times of elapsed realtime bars on any chart type. For example:

```
//@version=6
indicator("Previous closing time")

// Plot the `time_close[1]` value, representing the UNIX timestamp of the past bar's closing time.
// This plot used to show `na` on all realtime bars of tick charts and price-based charts.
plot(time_close[1], "Previous bar's closing timestamp")
```

## April 2025

The style parameter of the [ticker.renko()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.renko), [ticker.pointfigure()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.pointfigure), and [ticker.kagi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.kagi) functions accepts a new argument for box sizing: "PercentageLTP". When a call to these functions uses this style argument, the returned ticker ID refers to a non-standard chart dataset with box sizes based on a user-defined percentage of the last trading price.
