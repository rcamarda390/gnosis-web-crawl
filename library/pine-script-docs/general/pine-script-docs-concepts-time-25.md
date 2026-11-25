---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-26.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 1).

## ​time()​ and ​time_close()​ functions (cont. 1)

Where:
- functionName is the function’s identifier.
- The timeframe parameter accepts a [timeframe string](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) that defines the timeframe for the calculation. The function uses the script’s main timeframe if the argument is [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) or an empty string "".
- The optional session parameter accepts a [time-based session string](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) that defines the session’s start and end times (e.g., "0930-1600") and the days for which it applies (e.g., ":23456" means Monday - Friday). If the value does not specify the days, the session applies to all trading days automatically. The function returns UNIX timestamps only for the bars within the session. It returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if a bar’s time is outside the session. If the session argument is an empty string or not specified, the function uses the symbol’s session information.
- The optional timezone parameter accepts a valid [time zone string](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) that defines the time zone of the specified session. It does not change the meaning of returned UNIX timestamps, as they are time zone-agnostic. If the timezone argument is not specified, the function uses the exchange time zone ([syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone)).

## ​time()​ and ​time_close()​ functions (cont. 2)

- The optional bars_back parameter accepts an “int” value specifying the bar offset on the script’s main timeframe. If the value is positive, the function finds the bar that is N bars before the current bar on the main timeframe, then retrieves the timestamp of the corresponding bar on the timeframe specified by the timeframe argument. If the value is a negative number from -1 to -500, the function calculates the expected timestamp of the timeframe bar corresponding to N bars after the current bar on the main timeframe. The default is 0. See the [Calculating timestamps at bar offsets](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section to learn more about this parameter.
- The optional timeframe_bars_back parameter accepts an “int” value specifying the additional bar offset on the timeframe specified by the timeframe argument. If the value is positive, the function retrieves the timestamp of the timeframe bar that is N timeframe bars before the one corresponding to the bars_back offset. If the value is a negative number from -1 to -500, the function calculates the expected timestamp of the timeframe bar that is N timeframe bars after the one corresponding to the bars_back offset. The default is 0. See the [Calculating timestamps at bar offsets](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section to learn more about this parameter.

Similar to the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) and [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) variables, these functions behave differently on time-based and non-time-based charts.
