---
title: "Time: ​time​ and ​time_close​ variables (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time​ and ​time_close​ variables (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-12.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time​ and ​time_close​ variables (cont. 5).

## ​time​ and ​time_close​ variables (cont. 5)

```
//@version=6
indicator("`time_close` on non-time-based chart demo", overlay = true)

//@variable A formatted "string" containing the date and time that `time_close` represents in the exchange time zone.
string formattedCloseTime = str.format_time(time_close, format = "'Date and time:' yyyy-MM-dd HH:mm:ss")
//@variable A formatted "string" containing the date and time that `time` represents in the exchange time zone.
string formattedOpenTime = str.format_time(time, format = "'Date and time:' yyyy-MM-dd HH:mm:ss")

//@variable A "string" containing the `time_close` UNIX timestamp and the `formattedCloseTime`.
string closeTimeText = str.format("Close timestamp: {0,number,#}\n{1}", time_close, formattedCloseTime)
//@variable A "string" containing the `time` UNIX timestamp and the `formattedOpenTime`.
string openTimeText = str.format("Open timestamp: {0,number,#}\n{1}", time, formattedOpenTime)

// Define label colors for historical and realtime bars.
color closeLabelColor = barstate.islast ? color.purple : color.aqua
color openLabelColor  = barstate.islast ? color.green  : color.orange

// Draw a label at the `high` to display the `closeTimeText` and a label at the `low` to display the `openTimeText`,
// both anchored to the bar's `time`.
label.new(
      time, high, closeTimeText, xloc.bar_time, color = closeLabelColor, textcolor = color.white,
      size = size.large, textalign = text.align_left
 )
label.new(
      time, low, openTimeText, xloc.bar_time, color = openLabelColor, style = label.style_label_up,
      size = size.large, textcolor = color.white, textalign = text.align_left
 )

// Highlight the background yellow on the latest bar.
bgcolor(barstate.islast ? #f3de22cb : na, title = "Latest bar highlight")
```

## ​time​ and ​time_close​ variables (cont. 6)

Note that:
- The script draws up to 50 [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) because we did not specify a max_labels_count argument in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement.
- The [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function replaces [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values with 0 in its calculations, which is why it returns an incorrect date-time “string” on the last bar. A timestamp of 0 corresponds to the UNIX Epoch (00:00:00 UTC on January 1, 1970). However, the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) call does not specify a timezone argument, so it expresses the epoch’s date and time in the exchange time zone, which was five hours behind UTC at that point in time.
- The [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) function, which returns the closing timestamp of a bar on a specified timeframe within a given session, also returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on the open realtime bars of tick-based and price-based charts.

Scripts can retrieve a realtime bar’s closing time on tick charts and price-based charts once the bar is confirmed. The closing timestamp of an elapsed realtime bar is committed to the realtime data feed as soon as the bar closes, so its [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) value is no longer [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
