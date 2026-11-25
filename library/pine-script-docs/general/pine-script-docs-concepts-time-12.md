---
title: "Time: ​time​ and ​time_close​ variables (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time​ and ​time_close​ variables (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-13.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time​ and ​time_close​ variables (cont. 7).

## ​time​ and ​time_close​ variables (cont. 7)

To demonstrate this, we can modify the script above to use time_close[1] to output the previous bar’s closing time on each bar. The image below shows two highlighted realtime bars. When we executed the script on the chart, the first bar was initially an unconfirmed realtime bar. Its label shows the previous historical bar’s closing time. After some time, this realtime bar closed, and the second highlighted bar opened. The label on the new realtime bar shows the elapsed realtime bar’s closing time:

```
//@version=6
indicator("`time_close[1]` on non-time-based chart demo", overlay = true)

//@variable A formatted "string" containing the date and time that `time_close[1]` represents in the exchange time zone.
string formattedCloseTime = str.format_time(time_close[1], format = "'Date and time:' yyyy-MM-dd HH:mm:ss")

//@variable A "string" containing the `time_close[1]` UNIX timestamp and the `formattedCloseTime`.
string closeTimeText = str.format("Close timestamp of previous bar: {0,number,#}\n{1}", time_close[1], formattedCloseTime)

// Define label colors for historical and realtime bars.
color closeLabelColor = barstate.islast ? color.purple : color.aqua

// Draw a label at the `high` to display the `closeTimeText` anchored to the bar's `time`.
label.new(
      time, high, closeTimeText, xloc.bar_time, color = closeLabelColor, textcolor = color.white,
      size = size.large, textalign = text.align_left
 )

// Highlight the background yellow on the realtime bar.
bgcolor(barstate.islast ? #f3de22cb : na, title = "Realtime bar highlight")
```

## ​time​ and ​time_close​ variables (cont. 8)

Note that:
- A confirmed realtime bar is not the same as a historical bar. Pine’s [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) uses separate data feeds for realtime and historical data. The closing time of a confirmed realtime bar is committed to the realtime feed, until the script re-executes on the chart. Only then will this bar’s closing time load historically along with all the other closed bars.
- The [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast) value is true for all realtime bars in the dataset. Therefore, the elapsed realtime bar and the latest realtime bar both display a purple [label](https://www.tradingview.com/pine-script-docs/concepts/text-and-shapes/#labels) and highlighted [background](https://www.tradingview.com/pine-script-docs/concepts/backgrounds/). See the [Bar states](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md) page to learn more about the different barstate.* variables in Pine Script.
- The [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) function can similarly retrieve the previous bar’s closing time on price-based charts using a bars_back = 1 argument.
