---
title: "Other timeframes and data: Dynamic requests (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Dynamic requests (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-11.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Dynamic requests (cont. 2).

## Dynamic requests (cont. 2)

```
//@version=6
indicator("'series' arguments demo")

//@variable A "series" that cycles through four different symbol strings. Its value changes every five bars.
string symbolSeries = switch int(bar_index / 5) % 4
    1 => "NASDAQ:MSFT"
    2 => "NASDAQ:AMD"
    3 => "NASDAQ:INTC"
    =>   "AMEX:SPY"

//@variable The requested `close` value from one of the four `symbolSeries` values on the chart's timeframe.
float requestedClose = request.security(symbolSeries, timeframe.period, close)

// Plot the `requestedClose`.
plot(requestedClose, "Requested close", color.purple, 3)

// Draw a label displaying the requested symbol each time the `symbolSeries` changes.
if symbolSeries != symbolSeries[1]
    label.new(bar_index, requestedClose, symbolSeries, textcolor = color.white)
```

Note that:
- The script draws a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) every time the symbolSeries changes, to signify which symbol’s data the requestedClose currently represents.
- Pine v6 scripts enable dynamic requests by default, allowing this script to use a “series string” symbol argument in its [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call without error. If the dynamic behavior is disabled by including dynamic_requests = false in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration, then the “series” argument causes a compilation error.

An important limitation is that when using dynamic request.*() calls with “series” arguments or within [local scopes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md), scripts must request all required datasets while executing on historical bars. All request.*() calls on realtime bars can retrieve data from the datasets that the script previously accessed on historical bars, but they cannot request a new context or evaluate a new expression.

## Dynamic requests (cont. 3)

To illustrate this limitation, let’s revisit the above script. Notice that it requests [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) data for all four symbols on the chart’s timeframe during its historical executions. The external datasets for those four contexts are the only ones that any request.*() call on realtime bars can access.

Below, we changed the timeframe argument in the script’s [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call to specify that it requests symbolSeries data from the chart’s timeframe on historical bars and the “240” (240 minutes = 4H) timeframe on realtime bars. This version raises a runtime error on the first realtime tick, if it is run on any timeframe other than the 4H timeframe, because it cannot access the 4H data feeds without requesting them on historical bars first:

```
//@version=6
indicator("Invalid realtime request demo")

//@variable A "series" that cycles through four different symbol strings. Its value changes every five bars.
string symbolSeries = switch int(bar_index / 5) % 4
    1 => "NASDAQ:MSFT"
    2 => "NASDAQ:AMD"
    3 => "NASDAQ:INTC"
    =>   "AMEX:SPY"

// Request the `close` of the `symbolSeries` from the chart's timeframe on historical bars and the "240" (4H) timeframe
// on realtime bars. Causes a runtime error on the first realtime tick because the script did not previously access
// data from the "240" timeframe on any historical bars.
float requestedClose = request.security(symbolSeries, barstate.isrealtime ? "240" : timeframe.period, close)

// Plot the `requestedClose`.
plot(requestedClose, "Requested close", color.purple, 3)

// Draw a label displaying the requested symbol each time the `symbolSeries` changes.
if symbolSeries != symbolSeries[1]
    label.new(bar_index, requestedClose, symbolSeries, textcolor = color.white)
```

#### In local scopes
