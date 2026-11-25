---
title: "Times, dates, and sessions: How can I make an entire custom session visible? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions: How can I make an entire custom session visible? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-7.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions: How can I make an entire custom session visible? (cont. 1).

## How can I make an entire custom session visible? (cont. 1)

```
//@version=6
indicator("Highlight trading session", overlay=true)

string sessionInput = input.session("0900-1700:1234567", "Session")

if timeframe.in_seconds(timeframe.period) < 300
    runtime.error("This script only supports chart timeframes of 5 minutes or more.")

// Keep track of when the session started.
int sessionStart = na, int sessionEnd = na
int barsSince = ta.barssince(na(time(timeframe.period, sessionInput)))

if barstate.islast
    if na(time(timeframe.period, sessionInput))  // If this bar is not in a session..
        for i = 1 to 499  // ..search forward for the next session.
            int barStartTime = time(timeframe.period, sessionInput, bars_back = -i)
            if not na(barStartTime) and na(sessionStart)
                sessionStart := barStartTime
            if not na(sessionStart) and na(barStartTime)
                sessionEnd := time_close(timeframe.period, sessionInput, bars_back = -(i - 1))
                break
    else  // If this bar is in a session..
        if na(barsSince)
            sessionStart := na
        else
            int startBack = barsSince - 1  // ..find the start of the session..
            sessionStart := time(timeframe.period, sessionInput, bars_back = startBack)
        for i = 1 to 499  // ..and search forwards for the end of the session.
            int barStartTime = time(timeframe.period, sessionInput, bars_back = -i)
            if na(barStartTime) and na(sessionEnd)
                sessionEnd := time_close(timeframe.period, sessionInput, bars_back = -(i - 1))
                break

if not na(sessionStart) and not na(sessionEnd)  // If we found the start and end of the session..
    // ..set up the drawings
    var line     left_line = na,    line.delete(left_line)
    var line     right_line = na,   line.delete(right_line)
    var linefill session_fill = na, linefill.delete(session_fill)
    var label    sessionLabel = na, label.delete(sessionLabel)
    // ..draw the lines
    left_line := line.new(x1 = sessionStart, y1 = low - syminfo.mintick, x2 = sessionStart, y2 = high + syminfo.mintick,
      xloc = xloc.bar_time, extend = extend.both, color = color.green, width = 2)
    right_line := line.new(x1 = sessionEnd, y1 = low - syminfo.mintick, x2 = sessionEnd, y2 = high + syminfo.mintick,
      xloc = xloc.bar_time, extend = extend.both, color = color.green, width = 2)
    // ..draw the fill
    session_fill := linefill.new(left_line, right_line, color.new(color.green, 90))
    // .. and draw a label to show the session times.
    sessionLabel := label.new(x = sessionEnd, y = open, xloc = xloc.bar_time, yloc = yloc.price, text = "Start: "
      + str.format_time(sessionStart, "MM-dd HH:mm") + "\n" + "End: "
      + str.format_time(sessionEnd, "MM-dd HH:mm"), color = color.new(color.green, 50),
      style = label.style_label_left, textcolor = chart.fg_color, size = size.normal)
```

## How can I make an entire custom session visible? (cont. 2)

Note that:
- The lowest timeframe to use, assuming that the session allows 24-hour trading 7 days a week, to search forward one whole day, is 5 minutes. Therefore, if the chart timeframe is lower than “5m”, the script throws a runtime error.
- The script uses [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time-1) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions in loops, with positive and negative values for the bars_back parameter to search forwards and backwards in time.
