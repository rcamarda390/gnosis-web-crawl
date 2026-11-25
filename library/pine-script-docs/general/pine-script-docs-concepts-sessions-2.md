---
title: "Sessions: Using time-based sessions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: Using time-based sessions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-3.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: Using time-based sessions.

## Using time-based sessions

The [time() and time_close() functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) can accept time-based session strings as their session parameter arguments:
- The [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function returns a [UNIX timestamp](https://www.tradingview.com/pine-script-docs/concepts/@concepts/time/#unix-timestamps) for the opening time of the current bar, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if the bar is not in the specified session.
- The [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) function returns a UNIX timestamp for the closing time of the current bar, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if the bar is not in the specified session.

By testing for a returned [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value, scripts can use the above functions to check whether a particular bar falls within a certain session.

To interpret the time zone of the specified session, the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions use the time zone of the exchange by default, unless a timezone argument is specified. This time zone can be different from the chart time zone, depending on the chart’s settings. For more information on time zones, see the [Time zones](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section of the [Time](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) page.

Additionally, the [input.session()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.session) function also takes a time-based session string as its defval argument, to determine the input’s default value. Using this input type, users can define session times (but not days of the week) from a script’s “Inputs” tab. See the [Session input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) section for more information.

## Using time-based sessions (cont. 1)

NoteThe three functions mentioned above are the only ones that accept time-based string arguments. Scripts cannot use request.*() functions to get data from tickers created using time-based sessions – such usage requires [named sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md).

The following example script checks whether the start and end time of a bar fall within a user-defined session. If the bar’s opening time, as returned by [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time), is within the session (i.e., the value is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na)), the script draws a [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) above the bar. Similarly, if the closing time returned by [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), it draws a label below the bar. The labels display the bar open or close times and compare them to the selected session. Here, we run the script on an hourly chart with a short default morning session of “0900-1130”:
