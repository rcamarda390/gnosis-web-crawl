---
title: "Sessions: Requesting data from session-specific tickers (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: Requesting data from session-specific tickers (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-11.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: Requesting data from session-specific tickers (cont. 4).

## Requesting data from session-specific tickers (cont. 4)

```
//@version=6
indicator("Visualizing non-standard session data")

//@variable The ticker ID for the "Frankfurt trading hours" session of the current chart symbol.
string fwbRegularTicker = ticker.new(syminfo.prefix, syminfo.ticker, "fwb_regular")
//@variable The `close` price requested from the "Frankfurt trading hours" session of the chart's symbol.
float fwbClose = request.security(fwbRegularTicker, timeframe.period, close, barmerge.gaps_on)

// Plot the current chart `close` with a blue line, and the `fwbClose` with teal circles.
plot(close,    style = plot.style_linebr,  color = color.blue, linewidth = 3, title = "Chart Session Data")
plot(fwbClose, style = plot.style_circles, color = color.teal,  linewidth = 4, title = "Frankfurt Session Data")
```

Note that:
- The “Frankfurt trading hours” session is shorter than the “Regular trading hours” session.
- Running this script on a chart that does not define a named session "fwb_regular" plots circles for all the bars.

NoteIf a script attempts to retrieve data using a named session that does not exist for that symbol, the default session is used instead.

## Session variables reference

Programmers can use several built-in variables for session-related data.

## Market states

The following Boolean variables track whether the current bar belongs to the pre-market or post-market session:

|  Variable |  Description |
|  [session.ismarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ismarket) |  Is true when the bar belongs to regular trading hours. On “1D” and above timeframes, this variable is always true. |
|  [session.ispremarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispremarket) |  Is true when the bar belongs to the extended session preceding regular trading hours. Extended hours data is only shown on intraday timeframes; on “1D” and above, this variable is always false. |
|  [session.ispostmarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispostmarket) |  Is true when the bar belongs to the extended session following regular trading hours. Extended hours data is only shown on intraday timeframes; on “1D” and above, this variable is always false. |

For tickers without pre-market and post-market sessions, such as “BTCUSD”, [session.ismarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ismarket) is always true and [session.ispremarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispremarket) and [session.ispostmarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispostmarket) are always false.

For many futures symbols, Electronic trading hours (ETH) are considered the default session and use the named session "regular", so during those hours [session.ismarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ismarket) is true and [session.ispremarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispremarket) and [session.ispostmarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispostmarket) are both false.
