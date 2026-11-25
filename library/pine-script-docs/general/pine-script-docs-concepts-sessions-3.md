---
title: "Sessions: Using time-based sessions (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: Using time-based sessions (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-4.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: Using time-based sessions (cont. 2).

## Using time-based sessions (cont. 2)

```
//@version=6
indicator("Session bar checker", overlay = true)

//@variable The session to check for.
string sessionInput = input.session(defval = "0900-1130", title = "Session")

// Check whether the bar open and close times are within the session.
bool isBarOpenInSession  = not na(time("", sessionInput))
bool isBarCloseInSession = not na(time_close("", sessionInput))

// If the bar open time is in the session, show the bar opening time and the session in a label.
if isBarOpenInSession
    label.new(x = bar_index, y = high, text = "Bar open: " + str.format_time(time, "HH:mm") + "\nis in session " +
      sessionInput, color = color.green, style = label.style_label_down, textcolor = chart.fg_color, size = size.large)

// If the bar close time is in the session, show the bar *closing* time and the session in a label.
if isBarCloseInSession
    label.new(x = bar_index, y = low, text = "Bar close: " + str.format_time(time_close, "HH:mm") + "\nis in session " +
      sessionInput, color = color.red, style=label.style_label_up, textcolor = chart.fg_color, size = size.large)
```

Note that:
- The script draws labels for the opening and closing times of all bars that start within the session, even though the closing time of the last chart bar is outside the session. This is because the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions create their own bar representations according to their parameters. In the image above, which is of an hourly chart, the session ends at 11:30, so the final calculated bar representation in the session starts at 11:00 and ends at 11:30. Therefore, the last bar’s end time is reported as being within the session, even though the chart bar ends at 12:00.

NoticeTo avoid unexpected results, align the start and end times of time-based sessions with the start and end times of chart bars at the expected timeframe.

## Using time-based sessions (cont. 3)

Scripts can create dynamic sessions, whose values can change during script execution, by calculating a “series string” argument for the session parameter of the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) or [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions. The following example script creates a dynamic time-based session string that differs on weekdays and weekends. The script uses the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function to determine whether the current bar is within this dynamic session, and colors the background green if so:

```
//@version=6
indicator("Dynamic session by day", overlay = true)

// Define the weekday and weekend sessions.
//@variable A time-based session string that defines the session for weekdays (Mon-Fri).
string weekdaySessionInput = input.session(defval = "0800-1900:23456", title = "Weekday Session")
//@variable A time-based session string that defines the session for weekends (Sat-Sun).
string weekendSessionInput = input.session(defval = "1000-1200:17",    title = "Weekend Session")

//@variable A "series string" for the session, which sets the session times depending on what day it is.
string dynamicSession = (dayofweek >= dayofweek.monday and dayofweek <= dayofweek.friday) ? weekdaySessionInput
  : weekendSessionInput

// Use the `dynamicSession` string in the `time()` function to check if bar opening time is in the dynamic session.
//@variable Is `true` if the bar opens within the `dynamicSession` time, i.e., if `time()` does not return `na`.
bool isBarOpenInSession = not na(time(timeframe.period, dynamicSession))

// Color the background if the bar is within the session.
bgcolor(isBarOpenInSession ? color.new(color.green, 50) : na)
```
