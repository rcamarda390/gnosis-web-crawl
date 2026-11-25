---
title: "Other data and timeframes: What happens if I plot a moving average from the 1H timeframe on a different timeframe? (cont"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other data and timeframes: What happens if I plot a moving average from the 1H timeframe on a different timeframe? (cont."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-9.md
---

# Other data and timeframes

> Source: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other data and timeframes: What happens if I plot a moving average from the 1H timeframe on a different timeframe? (cont.

## What happens if I plot a moving average from the 1H timeframe on a different timeframe? (cont. 2)

```
//@version=6
indicator("HTF EMA", overlay = true)

// Input to specify the timeframe for `request.security() call.
string tfinput      = input.timeframe("60", "Timeframe for MA")

// @function            A wrapper for the `request.security()` function for non-repainting calls to HTFs.
// @param timeframe     Timeframe of the requested data.
//                      To use the chart's timeframe, use an empty string or the `timeframe.period` variable.
// @param expression    An expression to calculate and returne from the request.security() call's context.
// @returns             The result of the calculated expression.
htfSecurity(string timeframe, expression) =>
    result = request.security(syminfo.tickerid, timeframe, expression[1], lookahead = barmerge.lookahead_on)

// Calculate the moving average in the chart context.
float ma = ta.ema(close, 21)
// Calculate the moving average in the specified `tfInput` timeframe.
float htfMA = htfSecurity(tfinput, ma)

// Check whether the requested timeframe is greater or less than the chart's timeframe.
bool tfIsGreater = timeframe.in_seconds() < timeframe.in_seconds(tfinput)
bool tfIsLess    = timeframe.in_seconds() > timeframe.in_seconds(tfinput)

// Plot the HTF MA, the chart MA, or nothing, depending on the timeframe.
float maPlot = tfIsGreater ? htfMA : tfIsLess ? na : ma
plot(maPlot, "Requested MA", color.orange)

// Display a message in a table indicating that the requested timeframe is lower than the chart's timeframe, if applicable.
if barstate.islastconfirmedhistory and tfIsLess
    var table displayTable = table.new(position.bottom_right, 1, 1, color.new(color.yellow, 70))
    table.cell(displayTable, 0, 0, "Requested TF is lower than chart's TF\nNo MA displayed", text_color = color.red)
```

## Why do intraday price and volume values differ from values retrieved with ​request.security()​ at daily timeframes and higher?

Intraday [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) (OHLCV) values can be different from those from [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) at daily timeframes and higher for a number of reasons, including the following:
- Different data feeds: Certain trades (like block trades and OTC trades, especially in stocks) are recorded only at the end of the trading day, so their volume affects the End-of-Day (EOD) feed but not the intraday feed.
- Price discrepancies: There can be slight differences in prices between EOD and intraday data. For example, an EOD high might not match any intraday highs due to variations in data feeds.
- Extended hours data: EOD data feeds do not include information from trading outside regular hours, unlike some intraday feeds. For instance, the bars of an hourly chart might straddle the open of a session, mixing data from pre-market and regular trading.

For an extended list of factors with detailed explanations, refer to the [Data feeds](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section in the User Manual.

[

Previous

#### Indicators](/pine-script-docs/faq/indicators)[

Next

#### Programming](/pine-script-docs/faq/programming)
