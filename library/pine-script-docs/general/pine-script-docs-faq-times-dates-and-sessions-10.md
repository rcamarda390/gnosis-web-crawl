---
title: "Times, dates, and sessions: How can I detect bars opening at a specific hour?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions: How can I detect bars opening at a specific hour?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-11.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions: How can I detect bars opening at a specific hour?.

## How can I detect bars opening at a specific hour?

The following example script demonstrates three methods for detecting bars that open at 18:00 hours:

Check the current bar’s time

We check whether the built-in [hour](https://www.tradingview.com/pine-script-reference/v6/#var_hour) variable is equal to eighteen and the minute variable is equal to zero.

Detect the start of the session

Using the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function with a [time-based session string](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) returns the time of the current bar if it is within the session time. If it’s outside the session time, the function returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). We determine the first bar that falls within the session by verifying that the current returned time is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) but was [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) one bar earlier.

Check current time against a timestamp

We generate a timestamp using the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function by specifying 18 hours and 0 minutes, as well as the current day, month, and year. We then verify whether the bar’s time matches this timestamp.

```
//@version=6
indicator("18:00 hours", overlay = true)
int  timeInSession = time(timeframe = timeframe.period, session = "1800-1900")
int  timestamp1800 = timestamp(year, month, dayofmonth, 18, 00, 00)
bool method1 = hour == 18 and minute == 00
bool method2 = not na(timeInSession) and na(timeInSession[1])
bool method3 = timestamp1800 == time
plotchar(method1 ? 1 : na, "method1", "", location.abovebar, color.red,    text="1", size=size.tiny)
plotchar(method2 ? 2 : na, "method2", "", location.abovebar, color.orange, text="2\n‎", size=size.tiny)
plotchar(method3 ? 3 : na, "method3", "", location.abovebar, color.yellow, text="3\n‎\n‎", size=size.tiny)
```

## How can I detect bars opening at a specific hour? (cont. 1)

Note that:
- To ensure that the numbers do not plot on top of one another, we use the technique described in the FAQ entry [How can I stack plotshape text?](by-subject/pine-script-docs/general/pine-script-docs-faq-strings-and-formatting.md)

## Can I time the duration of a condition?

Normally, variables reset every time the script performs a new iteration. This process is called rollback and is described in the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page of the User Manual.

By contrast, variables declared with [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) preserve their values between realtime updates. This behavior allows scripts to track conditions during bars.

The following example script uses the secondsSince() function from the PineCoders’ [time](https://www.tradingview.com/script/tyeeNU9I-Time/) library. This function uses variables declared with [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) to track the number of seconds that elapse within a realtime bar while a condition remains true. Our script waits for price to move a user-defined number of ticks from the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), and then starts a timer. When the appropriate number of seconds elapses, it triggers an alert. A table displays these conditions in real time.
