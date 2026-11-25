---
title: "Lines and boxes: Historical buffer and ​max_bars_back​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Historical buffer and ​max_bars_back​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-34.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Historical buffer and ​max_bars_back​.

## Historical buffer and ​max_bars_back​

Using [barstate.isrealtime](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isrealtime) in combination with drawings may sometimes produce unexpected results. For example, the intention of this script is to ignore all historical bars and draw horizontal lines spanning 300 bars back on realtime bars:

```
//@version=6
indicator("Historical buffer demo", overlay = true)

//@variable A `chart.point` at the `bar_index` from 300 bars ago and current `close`.
firstPoint = chart.point.from_index(bar_index[300], close)
//@variable The current bar's `chart.point` containing the current `close`.
secondPoint = chart.point.now(close)

// Draw a new line on realtime bars.
if barstate.isrealtime
    line.new(firstPoint, secondPoint)
```

However, it will fail at runtime and raise an error. The script fails because it cannot determine the buffer size for historical values of the underlying [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) series. Although the code doesn't contain the built-in [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) variable, the built-in [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) uses the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) series in its inner workings. Therefore, accessing the value of the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) from 300 bars back requires the history buffer of the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) series to be at least 300 bars.

## Historical buffer and ​max_bars_back​ (cont. 1)

Pine Script includes a mechanism that detects the required historical buffer size automatically in most cases. It works by letting the script access historical values any number of bars back for a limited duration. In this script's case, using [barstate.isrealtime](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isrealtime) to control the drawing of lines prevents it from accessing the historical series, so it cannot infer the required historical buffer size, and the script fails.

The simple solution to this issue is to use the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function to explicitly define the historical buffer of the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) series before evaluating the [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md):

```
//@version=6
indicator("Historical buffer demo", overlay = true)

//@variable A `chart.point` at the `bar_index` from 300 bars ago and current `close.
firstPoint = chart.point.from_index(bar_index[300], close)
//@variable The current bar's `chart.point` containing the current `close`.
secondPoint = chart.point.now(close)

// Explicitly set the historical buffer of the `time` series to 300 bars.
max_bars_back(time, 300)

// Draw a new line on realtime bars.
if barstate.isrealtime
    line.new(firstPoint, secondPoint)
```

Such issues can be confusing, but they're quite rare. The Pine Script team hopes to eliminate them over time.

[

Previous

#### Levels](/pine-script-docs/visuals/levels)[

Next

#### Plots](/pine-script-docs/visuals/plots)
