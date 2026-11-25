---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-28.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 5).

## ​time()​ and ​time_close()​ functions (cont. 5)

This simple script identifies when a bar on the chart’s timeframe opens at or after 11:00 and before 13:00 in the exchange time zone on any trading day. It calls [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) with [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) as the timeframe argument and the "1100-1300" [session string](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) as the session argument, and then verifies whether the returned value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) with the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na) function. When the value is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the script highlights the chart’s background to indicate that the bar opened in the session:

```
//@version=6
indicator("Testing for session bars demo", overlay = true)

//@variable Checks if the bar opens between 11:00 and 13:00. Is `true` if the `time()` function does not return `na`.
bool inSession = not na(time(timeframe.period, "1100-1300"))

// Highlight the background of the bars that are in the session "11:00-13:00".
bgcolor(inSession ? color.rgb(155, 39, 176, 80) : na)
```

## ​time()​ and ​time_close()​ functions (cont. 6)

Note that:
- The session argument in the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) call represents an interval in the exchange time zone because [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) is the default timezone argument.
- The session string expresses the start and end times in the "HHmm-HHmm" format, where "HH" is the two-digit hour and "mm" is the two-digit minute. Session strings can also specify the weekdays a session applies to. However, the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) call’s session argument ("1100-1300") does not include this information, which is why it considers the session valid for every day. See the [Sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) page to learn more.

When using session strings in [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) calls, it’s crucial to understand that such strings define start and end times in a specific [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). The local hour and minute in one region may not correspond to the same point in UNIX time as that same hour and minute in another region. Therefore, calls to these functions with different timezone arguments can return non-na timestamps at different times, as the specified [time zone string](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) changes the meaning of the local times represented in the session argument.
