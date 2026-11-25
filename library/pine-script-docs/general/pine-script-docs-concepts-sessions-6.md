---
title: "Sessions: Retrieving named sessions (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: Retrieving named sessions (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-7.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: Retrieving named sessions (cont. 1).

## Retrieving named sessions (cont. 1)

For most US equities, the string "regular" is equivalent to the built-in constant [session.regular](https://www.tradingview.com/pine-script-reference/v6/#const_session.regular), and the string "extended" is equivalent to the built-in constant [session.extended](https://www.tradingview.com/pine-script-reference/v6/#const_session.extended). However, this is not always the case. Let’s look at the same script applied to the “S&P 500 E-mini futures” chart (ticker “ES1!”), with the “Electronic trading hours” session selected:

In the example above, the table shows that the active session is "regular", even though the chart displays the “Electronic trading hours” session, which is longer than the “Regular trading hours” session. If we switch to “Regular trading hours” on this chart, the active session is "us_regular", not "regular".

NoticeFor most futures contracts, the longer, electronic session “ETH” is considered the default, and therefore uses the session "regular". There is no “Extended trading hours” session available on the chart, and using [session.extended](https://www.tradingview.com/pine-script-reference/v6/#const_session.extended) is equivalent to [session.regular](https://www.tradingview.com/pine-script-reference/v6/#const_session.regular).

Now let’s look at some non-standard named sessions. Applying our previous example script to the “DAX Futures” chart (ticker “FDAX1!”), we can choose between the “Regular trading hours”, “Xetra trading hours”, and “Frankfurt trading hours” sessions on the chart, and the script displays the active session as "regular", "xetr_regular", and "fwb_regular", respectively:

## Creating a session-specific ticker

A script can create a ticker that uses a specific session by using [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.new) or [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify). Both functions create a new ticker identifier, which can specify additional session and pricing modifiers for the requested context. The only practical difference between the two functions is that [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.new) creates a ticker from an exchange prefix and ticker name (two separate “string” arguments), whereas [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify) modifies a full ticker ID ("prefix:ticker" as one “string” argument, or a tickerid string with additional modifiers returned from ticker.*()).

For more information about the available ticker.*() functions, see the [Custom contexts](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page.

## Creating a session-specific ticker (cont. 1)

The example script below creates the following five tickers for the “NASDAQ:AAPL” US equity and displays them in a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) for comparison:
1. A new ticker with the default session, using [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify).
1. A new ticker with the default session, using [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.new).
1. A new ticker with an extended session, using [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.new).
1. A modified version of the first ticker with an extended session, using [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify).
1. A new ticker with an extended session, using [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify).
