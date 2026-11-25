---
title: "Lines and boxes: Modifying boxes (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Modifying boxes (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-18.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Modifying boxes (cont. 2).

## Modifying boxes (cont. 2)

This example uses boxes to visualize the ranges of upward and downward bars with the highest [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) over a user-defined timeframe. When the script detects a new bar on the specified timeframe with [timeframe.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.change), it assigns new boxes to the upBox and downBox variables, resets the upVolume and downVolume values, and highlights the chart background.

When an upward or downward bar's [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) exceeds the upVolume or downVolume, the script updates the volume-tracking variables and calls [box.set_top_left_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_top_left_point) and [box.set_bottom_right_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_bottom_right_point) to update the upBox or downBox coordinates. The setters use the information from the [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) created with [chart.point.now()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.now) and [chart.point.from_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.from_time) to project that bar's [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) values from the current time to the closing time of the specified timeframe:
