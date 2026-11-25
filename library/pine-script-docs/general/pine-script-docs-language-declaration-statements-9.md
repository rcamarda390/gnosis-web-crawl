---
title: "Declaration statements: ​timeframe​ and ​timeframe_gaps​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​timeframe​ and ​timeframe_gaps​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-10.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​timeframe​ and ​timeframe_gaps​.

## ​timeframe​ and ​timeframe_gaps​

The timeframe parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement sets the script’s main timeframe. It enables the script to perform calculations on the data for a different timeframe than that of the chart without requiring request.*() function calls. The parameter accepts a valid [timeframe string](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md), such as "1D" for the daily timeframe or "30" for the 30-minute timeframe. If an argument is not specified, or if the value is an empty string (""), the script executes on the data for the current chart’s timeframe.

TipScripts can retrieve a string representing the main timeframe specified in the declaration statement, even while executing other data requests with request.*() calls, by using the [timeframe.main_period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.main_period) variable.

The timeframe_gaps parameter determines how the script handles time gaps when plotting data from a higher timeframe. It allows an argument only if the declaration statement also includes a timeframe argument. The parameter works similarly to the [gaps](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) parameter of [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) and other request.*() functions. If the value is true (default), the script plots values only on the chart bars where new, confirmed data is available from the specified timeframe, and displays [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) results on other bars. If false, the script plots the last retrieved values from the higher timeframe on the chart bars where new data is not available.

## ​timeframe​ and ​timeframe_gaps​ (cont. 1)

NoteThe [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement can include arguments for these parameters only if the script does not use [drawing objects](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function calls, because scripts cannot evaluate outputs from such code on other datasets.

If the declaration statement specifies a timeframe argument, the script automatically adds a “Calculation” group with a “Timeframe” input to the “Settings/Inputs” tab. If the statement includes a timeframe_gaps argument, the script also adds a “Wait for timeframe closes” input below the “Timeframe” input. These inputs enable users to customize the script’s main timeframe and its gap-handling behavior without modifying the source code. To learn more about them, see the [Leveraging multi-timeframe analysis](https://www.tradingview.com/support/solutions/43000591555-leveraging-multi-timeframe-analysis/) article in our Help Center.

The following example demonstrates the behavior of both parameters. The indicator below calculates and plots the 14-bar average of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values on a specified timeframe. The [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement includes "1D" as the timeframe argument, so it performs calculations using daily data for the current chart’s symbol by default, regardless of the chart’s timeframe. On an intraday chart, the script plots an “x-cross” shape only on the last chart bar for each trading day by default, and [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on other bars, because the declaration statement also includes the argument timeframe_gaps = true:
