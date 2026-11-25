---
title: "Time: ​time_tradingday​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time_tradingday​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-14.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time_tradingday​.

## ​time_tradingday​

The [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) variable holds a [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representing the starting time (00:00 UTC) of the last trading day in the current bar’s final session. It is helpful primarily for date and time calculations on time-based charts for symbols with overnight sessions that start and end on different calendar days.

On “1D” and lower timeframes, the [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) timestamp corresponds to the beginning of the day when the current session ends, even for bars that open and close on the previous day. For example, the “Monday” session for “EURUSD” starts on Sunday at 17:00 and ends on Monday at 17:00 in the [exchange time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). The [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) values of all intraday bars within the session represent Monday at 00:00 UTC.

On timeframes higher than “1D”, which can cover multiple sessions, [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) holds the timestamp representing the beginning of the last calendar day of the bar’s final trading session. For example, on a “EURUSD, 1W” chart, the timestamp represents the start of the last trading day in the week, which is typically Friday at 00:00 UTC.

## ​time_tradingday​ (cont. 1)

The script below demonstrates how the [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) and [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) variables differ on Forex symbols. On each bar, it draws [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) to display strings containing the variables’ [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) and [formatted dates and times](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). It also uses the [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth) function to calculate the UTC calendar day from both timestamps, highlighting the background when the calculated days do not match.

When applied to the “FXCM:EURUSD” chart with the “3h” (“180”) timeframe, the script highlights the background of the first bar in each session, as each session opens on the previous calendar day. The [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth) call that uses [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) calculates the opening day on the session’s first bar, whereas the call that uses [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) calculates the day when the session ends:
