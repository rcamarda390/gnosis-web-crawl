---
title: "Sessions: Using time-based sessions (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: Using time-based sessions (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-5.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: Using time-based sessions (cont. 4).

## Using time-based sessions (cont. 4)

Scripts can retrieve the opening and closing times for a bar other than the current bar by using the bars_back parameter of the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions. For a positive bars_back value, the functions count that number of bars backward relative to the current bar, i.e., they retrieve times from past bars. Passing a negative bars_back integer retrieves the UNIX timestamp for a bar up to 500 bars in the future.

The following script determines if a user-defined session is currently active by checking if the last bar is in the session. If so, the script displays the ending time of the active session in a [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) positioned on the future bar that marks the end of the session. To find the last valid bar closing time in the session, the script uses a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) to increment a dynamic bars_back argument for [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close), stopping the loop when the returned closing time is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). If the session is not active, the label displays a message to that effect at the current bar.

On the example chart below, we added a [vertical line](https://www.tradingview.com/support/solutions/43000518093-vertical-line/) using the chart’s [drawing tools](https://www.tradingview.com/support/solutions/43000703396-drawing-tools-available-on-tradingview/) to show that the bar time matches the session label:

## Using time-based sessions (cont. 5)

```
//@version=6
indicator("End of this session", overlay = true)

//@variable The session to check for. It applies every day of the week.
string sessionInput = input.session("0900-1700:1234567", "Session")

if barstate.islast
    bool isInSession = not na(time(timeframe.period, sessionInput))
    //@variable A UNIX timestamp for the closing time of the final bar in the active session, used to position the label.
    //  If session is not active, then the `time_close` of the current bar anchors the label instead.
    var int sessionEndTime = time_close

    // If the current bar is in the session, search forwards for the end of the session.
    if isInSession
        for i = 1 to 499
            // Check closing time of the next future bar, using dynamic `bars_back` argument.
            //@variable On each loop iteration, holds the closing time of the next future bar, to test if `na`.
            int futureBarCloseTime = time_close(timeframe.period, sessionInput, bars_back = -i)
            if na(futureBarCloseTime)
                break
            else
                // Update `sessionEndTime` to hold the last valid closing time found.
                sessionEndTime := futureBarCloseTime

    // Draw a label to show the session's end time. If bar is not in the session, display a message to that effect.
    var label sessionLabel = label.new(na, na, xloc = xloc.bar_time, yloc = yloc.price, text = na,
         color = color.new(color.green, 50), style = label.style_label_left, textcolor = chart.fg_color)
    //@variable The timestamp used to anchor the label either at the session's end or the current bar's closing time.
    int labelTime = isInSession ? sessionEndTime : time_close
    //@variable If session is active, text shows the "string" representation of the session's ending time.
    string labelText = isInSession ? "This session ends:\n" + str.format_time(labelTime, "HH:mm") :
         "Current bar is not in session"
    // Update the `x`, `y`, and `text` properties of the label.
    sessionLabel.set_xy(labelTime, open)
    sessionLabel.set_text(labelText)
```
