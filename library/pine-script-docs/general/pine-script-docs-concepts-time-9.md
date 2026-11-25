---
title: "Time: ​time​ and ​time_close​ variables (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time​ and ​time_close​ variables (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-10.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time​ and ​time_close​ variables (cont. 1).

## ​time​ and ​time_close​ variables (cont. 1)

```
//@version=6
indicator("`time` and `time_close` demo", overlay = true, max_labels_count = 500)

//@variable A "string" representing the hour, minute, and second of the bar's opening time in the exchange time zone.
string openTimeString = str.format_time(time, "HH:mm:ss")
//@variable A "string" representing the hour, minute, and second of the bar's closing time in the exchange time zone.
string closeTimeString = str.format_time(time_close, "HH:mm:ss")

//@variable Is `label.style_label_down` when the `open` is higher than `close`, `label.style_label_up` otherwise.
string openLabelStyle  = open > close ? label.style_label_down : label.style_label_up
//@variable Is `label.style_label_down` when the `close` is higher than `open`, `label.style_label_up` otherwise.
string closeLabelStyle = close > open ? label.style_label_down : label.style_label_up

// Draw labels anchored to the bar's `time` to display the `openTimeString` and `closeTimeString`.
label.new(time, open,  openTimeString,  xloc.bar_time, yloc.price, color.orange, openLabelStyle,  color.white)
label.new(time, close, closeTimeString, xloc.bar_time, yloc.price, color.blue,   closeLabelStyle, color.white)

if barstate.islast
    //@variable A `table` displaying the last bar's *unformatted* UNIX timestamps.
    var table t = table.new(position.bottom_right, 2, 2, bgcolor = #ffe70d)
    // Populate the `t` table with "string" representations of the the "int" `time` and `time_close` values.
    t.cell(0, 0, "`time`")
    t.cell(1, 0, str.tostring(time))
    t.cell(0, 1, "`time_close`")
    t.cell(1, 1, str.tostring(time_close))
```

## ​time​ and ​time_close​ variables (cont. 2)

Note that:
- This script’s [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) calls include [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_time) as the xloc argument and [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) as the x argument to anchor the drawings to bar opening times.
- The formatted strings express time in the exchange time zone because we did not specify timezone arguments in the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) calls. NYSE, our chart symbol’s exchange, is in the “America/New_York” time zone (UTC-4/-5).
- Although our example chart uses an hourly timeframe, the [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) and the [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) at the end of the chart show that the last bar closes only 30 minutes (1,800,000 milliseconds) after opening. This behavior occurs because the chart aligns bars with [session](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) opening and closing times. A session’s final bar closes when the session ends, and a new bar opens when a new session starts. A typical session on our 60-minute chart with regular trading hours (RTH) spans from 09:30 to 16:00 (6.5 hours). The chart divides this interval into as many 60-minute bars as possible, starting from the session’s opening time, which leaves only 30 minutes for the final bar to cover.

It’s crucial to note that unlike the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) variable, which has consistent behavior across chart types, [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) behaves differently on time-based and non-time-based charts.
