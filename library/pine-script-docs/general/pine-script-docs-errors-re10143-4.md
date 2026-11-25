---
title: "pine-script-docs errors--RE10143: Historical buffer errors in realtime drawings"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10143
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10143: Historical buffer errors in realtime drawings."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143-5.md
---

# pine-script-docs errors--RE10143

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10143 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10143: Historical buffer errors in realtime drawings.

## Historical buffer errors in realtime drawings

A common cause of the historical offset error is the creation of [drawing objects](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that anchor to the past while the script executes on realtime bars. All Pine drawings that rely on chart coordinates convert their x-coordinates into timestamps by referencing the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) series internally, even if the programmer defines those coordinates using [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) values.

Therefore, if a script draws into the past on realtime bars and raises this error, the typical solution is to set an explicit buffer size for the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) variable.

For example, the script below draws a horizontal [line](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) from the bar at bar_index - 500 to the current bar while executing on realtime bars only. The script loads successfully across historical bars, but it quickly halts and raises the historical offset error on the first realtime tick. Although the script does not explicitly use the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator, the line drawing itself references the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) series internally to convert its x1 and x2 coordinates. Converting the x1 coordinate to a timestamp requires access to the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) value from 500 bars back. However, the default buffer for that series stores fewer than 500 past values, because the script does not request the value from 500 bars back while it loads across the historical dataset:

## Historical buffer errors in realtime drawings (cont. 1)

```
//@version=6
indicator("Realtime buffer error from a drawing demo")

if barstate.isrealtime
    // This call causes an error on the first realtime tick.
    // Pine drawings internally convert index-based x-coordinates into *timestamps* by referencing values
    // from the `time` series. The coordinate `bar_index - 500` converts to `time[500]` internally, but the default
    // buffer in this example stores data for *fewer* than 500 past `time` values.
    line.new(x1 = bar_index - 500, y1 = close, x2 = bar_index, y2 = close)
```

To resolve the error, programmers must use any of the techniques described in the [Potential fixes](by-subject/pine-script-docs/general/pine-script-docs-errors-re10143.md) section to explicitly set the size of the historical buffer for the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) series. The simplest solution is to use the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function to set the appropriate buffer size.

In the script version below, we added the call max_bars_back(time, 500) to specify that the buffer for the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) series stores values for the latest 500 past bars. This change prevents the script from requesting a value that is outside the buffer’s boundaries when converting the bar_index - 500 coordinate into a timestamp:

```
//@version=6
indicator("Preventing time-related buffer errors in realtime drawings demo")

if barstate.isrealtime
    // Draws a horizontal line from the bar 500 bars back to the current bar.
    line.new(x1 = bar_index - 500, y1 = close, x2 = bar_index, y2 = close)

// This call ensures that the buffer for the `time` series contains a sufficient history for the line drawing to convert
// its `x1` coordinate into a timestamp. With an appropriate buffer size defined, no error occurs.
max_bars_back(time, 500)
```

[

Previous

#### RE10139](/pine-script-docs/errors/RE10139)
