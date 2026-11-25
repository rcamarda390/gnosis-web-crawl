---
title: "Release notes: September 2023"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: September 2023."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-24.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: September 2023.

## September 2023

New functions were added:
- [strategy.default_entry_qty()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.default_entry_qty) - Calculates the default quantity, in units, of an entry order from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.entry) or [strategy.order()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.order) if it were to fill at the specified fill_price value.
- [chart.point.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_chart.point.new) - Creates a new [chart.point](https://www.tradingview.com/pine-script-reference/v5/#type_chart.point) object with the specified time, index, and price.
- [request.seed()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.seed) - Requests data from a user-maintained GitHub repository and returns it as a series. An in-depth tutorial on how to add new data can be found [here](https://github.com/tradingview-pine-seeds/docs).
- [ticker.inherit()](https://www.tradingview.com/pine-script-reference/v5/#fun_ticker.inherit) - Constructs a ticker ID for the specified symbol with additional parameters inherited from the ticker ID passed into the function call, allowing the script to request a symbol's data using the same modifiers that the from_tickerid has, including extended session, dividend adjustment, currency conversion, non-standard chart types, back-adjustment, settlement-as-close, etc.
- [timeframe.from_seconds()](https://www.tradingview.com/pine-script-reference/v5/#fun_timeframe.from_seconds) - Converts a specified number of seconds into a valid timeframe string based on our [timeframe specification format](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md).

## September 2023 (cont. 1)

The dividends.* namespace now includes variables for retrieving future dividend information:
- [dividends.future_amount](https://www.tradingview.com/pine-script-reference/v5/#var_dividends.future_amount) - Returns the payment amount of the upcoming dividend in the currency of the current instrument, or na if this data isn't available.
- [dividends.future_ex_date](https://www.tradingview.com/pine-script-reference/v5/#var_dividends.future_ex_date) - Returns the Ex-dividend date (Ex-date) of the current instrument's next dividend payment, or na if this data isn't available.
- [dividends.future_pay_date](https://www.tradingview.com/pine-script-reference/v5/#var_dividends.future_pay_date) - Returns the Payment date (Pay date) of the current instrument's next dividend payment, or na if this data isn't available.

The [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security_lower_tf) function has a new parameter:
- ignore_invalid_timeframe - Determines how the function behaves when the chart's timeframe is smaller than the timeframe value in the function call. If false, the function will raise a runtime error and halt the script's execution. If true, the function will return na without raising an error.

Users can now explicitly declare variables with the const, simple, and series type qualifiers, allowing more precise control over the types of variables in their scripts. For example:

```
//@version=5
indicator("My script")

//@variable A constant `string` used as the `title` in the `plot()` function.
const string plotTitle = "My plot"
//@variable An `int` variable whose value is consistent after the first chart bar.
simple int a = 10
//@variable An `int` variable whose value can change on every bar.
series int b = bar_index

plot(b % a, title = plotTitle)
```
