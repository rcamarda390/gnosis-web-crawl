---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 13)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 13)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-32.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 13).

## ​time()​ and ​time_close()​ functions (cont. 13)

The bars_back parameter controls the bar offset on the script’s main timeframe, and the timeframe_bars_back parameter controls the bar offset on the separate timeframe specified by the timeframe argument. A call to either function evaluates both offsets in succession to determine the returned timestamp:
1.

The call evaluates the bars_back offset. If the value is a positive number from 1 to 5000, the call finds the bar that is the specified number of bars before the current one on the main timeframe, then retrieves the time of the corresponding timeframe bar. If the value is a negative number from -1 to -500, the call calculates the expected time of the timeframe bar corresponding to N main-timeframe bars after the current bar. If the value is 0 (default), the call retrieves the time of the current timeframe bar.
1.

The call evaluates the timeframe_bars_back offset for the specified timeframe to determine the final timestamp. If the value is positive and less than or equal to 5000, the call returns the timestamp for the timeframe bar that is the specified number of periods before the one corresponding to the bars_back offset. If the value is negative and greater than or equal to -500, the call returns the expected timestamp of the timeframe bar that is N periods after the one corresponding to the bars_back offset. If the value is 0 (default), the call does not apply an additional timeframe-based offset to the calculation.

## ​time()​ and ​time_close()​ functions (cont. 14)

The following example shows how the bars_back and timeframe_bars_back parameters work together in timestamp calculations. The script below creates three drawings on the last historical bar, anchored to the results from different [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) calls that return timestamps based on a specified chart bar offset (chartOffsetInput) and a higher-timeframe (HTF) offset (tfOffsetInput):
- The first drawing is a vertical [line](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) indicating the chart bar at the bars_back offset (chartOffsetInput), which the other drawings use in their timestamp calculations. The line uses the value from time("", bars_back = chartOffsetInput) as the x1 and x2 coordinates.
- The second is a blue [box](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) showing the range of the higher-timeframe (HTF) bar that contains the offset chart bar indicated by the line. It uses the value of time(tfInput, bars_back = chartOffsetInput) as the left coordinate, and the value of time_close(tfInput, bars_back = chartOffsetInput) as the right coordinate.
- The third is a purple box that shows the range of the HTF bar that is tfOffsetInput periods away from the HTF bar represented by the blue box. The [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) calls for this box use the same timeframe and bars_back arguments as those for the blue box, and they include timeframe_bars_back = tfOffsetInput to apply the additional HTF bar offset.

Both boxes also display [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) opening and closing timestamps, expressed in the exchange time zone, to show the time ranges covered by their respective periods:
