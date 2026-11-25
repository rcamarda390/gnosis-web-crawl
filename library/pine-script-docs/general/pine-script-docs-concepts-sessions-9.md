---
title: "Sessions: Requesting data from session-specific tickers (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: Requesting data from session-specific tickers (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-10.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: Requesting data from session-specific tickers (cont. 2).

## Requesting data from session-specific tickers (cont. 2)

```
//@version=6
indicator("Visualizing extended session data")

//@variable The ticker ID for the extended session of the current chart symbol.
string extendedTicker  = ticker.new(syminfo.prefix, syminfo.ticker, "extended")
//@variable The ticker ID for the regular session of the current chart symbol.
string regularTicker   = ticker.new(syminfo.prefix, syminfo.ticker, "regular")
//@variable The ticker ID for the "us_regular" session of the current chart symbol.
string usRegularTicker = ticker.new(syminfo.prefix, syminfo.ticker, "us_regular")

//@variable The `close` price requested from the extended session of the chart's symbol.
float extendedClose   = request.security(extendedTicker,  timeframe.period, close, barmerge.gaps_on)
//@variable The `close` price requested from the regular session of the chart's symbol.
float regularClose    = request.security(regularTicker,   timeframe.period, close, barmerge.gaps_on)
//@variable The `close` price requested from the "us_regular" session of the chart's symbol.
float usRegularClose  = request.security(usRegularTicker, timeframe.period, close, barmerge.gaps_on)

// Plot the `usRegularClose` with a blue line.
plot(usRegularClose, style = plot.style_linebr,  color = color.blue,  linewidth = 6, title = "US Regular Session Data")
// Plot the `extendedClose` with a black line, and the `regularClose` with red circles.
plot(extendedClose,  style = plot.style_linebr,  color = color.black, linewidth = 2, title = "Extended Session Data")
plot(regularClose,   style = plot.style_circles, color = color.red,   linewidth = 4, title = "Regular Session Data")
```

## Requesting data from session-specific tickers (cont. 3)

Note that:
- The new usRegularClose plot, as we expect, displays prices only during the regular trading hours.
- We replaced [session.regular](https://www.tradingview.com/pine-script-reference/v6/#const_session.regular) with the string "regular", and [session.extended](https://www.tradingview.com/pine-script-reference/v6/#const_session.extended) with the string "extended" in the other two [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.new) function calls, just to show that these values are equivalent.

Lastly, let’s look at an example of using data from non-standard sessions. By applying the first example script from the [Retrieving named sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) section to the “DAX Futures chart” (ticker “FDAX1!”), we discovered that the chart sessions “Regular trading hours”, “Xetra trading hours”, and “Frankfurt trading hours” have the named sessions "regular", "xetr_regular", and "fwb_regular", respectively. The following example plots the chart’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices with a blue line, and requests the “Frankfurt trading hours” session’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices to plot with teal circles. Here we run the script on the hourly “FDAX1!” chart with “Regular trading hours” selected on the chart:
