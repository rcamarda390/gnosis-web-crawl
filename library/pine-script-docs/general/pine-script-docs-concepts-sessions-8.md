---
title: "Sessions: Requesting data from session-specific tickers"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: Requesting data from session-specific tickers."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-9.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: Requesting data from session-specific tickers.

## Requesting data from session-specific tickers

Scripts use session-specific tickers in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls to retrieve data from that particular session.

This simple example script visualizes the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices of the current asset from both the regular and extended sessions, using the [syminfo.prefix](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.prefix) and [syminfo.ticker](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.ticker) variables to create session-specific tickers for the symbol currently on the chart. It plots the prices from the extended session as a black line, and the prices from the regular session as red circles. First, we run the script on a 30-minute chart of “NASDAQ:AAPL”, with the “Extended trading hours” session selected:

```
//@version=6
indicator("Visualizing extended session data")

//@variable The ticker ID for the extended session of the current chart symbol.
string extendedTicker = ticker.new(syminfo.prefix, syminfo.ticker, session.extended)
//@variable The ticker ID for the regular session of the current chart symbol.
string regularTicker  = ticker.new(syminfo.prefix, syminfo.ticker, session.regular)

//@variable The `close` price requested from the extended session of the chart's symbol.
float extendedClose  = request.security(extendedTicker, timeframe.period, close, barmerge.gaps_on)
//@variable The `close` price requested from the regular session of the chart's symbol.
float regularClose   = request.security(regularTicker, timeframe.period, close, barmerge.gaps_on)

// Plot the `extendedClose` with a black line, and the `regularClose` with red circles.
plot(extendedClose,  style = plot.style_linebr,  color = color.black, linewidth = 2, title = "Extended Session Data")
plot(regularClose,   style = plot.style_circles, color = color.red,   linewidth = 4, title = "Regular Session Data")
```

## Requesting data from session-specific tickers (cont. 1)

Note that:
- The chart automatically highlights the backgrounds for extended hours based on its “Symbol/Data Modification” settings; this is not controlled by the script.
- The plot(regularClose) call does not plot any circles during the pre-market and post-market sessions. This is because the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call for regularClose allows data [gaps](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) by using [barmerge.gaps_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.gaps_on), so it returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for chart bars outside the regular trading session.
- The extended and regular closing prices have the same values on the 30-minute chart above. Running the same script on an hourly chart instead produces different values for the extended and regular closing prices, because the regular session starts at 09:30 and not on the hour.

Now let’s run the same script on the “S&P 500 E-mini futures” chart (ticker “ES1!”), with the “Electronic trading hours” session selected:

Notice that both plots are exactly the same, covering the entire extended trading session. This is because, as we saw in the [Retrieving named sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) section, most US futures symbols use "regular" and "us_regular" as their session names. We can update our code to add a third plot that uses the "us_regular" session:
