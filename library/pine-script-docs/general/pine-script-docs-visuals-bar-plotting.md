---
title: "Bar plotting"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/bar-plotting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Bar plotting."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-plotting-2.md
---

# Bar plotting

> Source: https://www.tradingview.com/pine-script-docs/visuals/bar-plotting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Bar plotting.

## Introduction

The [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) built-in function is used to plot candles. [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar) is used to plot conventional bars.

Both functions require four arguments that will be used for the OHLC prices ([open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close)) of the bars they will be plotting. If one of those is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), no bar is plotted.

## Plotting candles with ​plotcandle()​

The signature of [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) is:

```

plotcandle(open, high, low, close, title, color, wickcolor, editable, show_last, bordercolor, display) → void
```

This plots simple candles, all in blue, using the habitual OHLC values, in a separate pane:

```
//@version=6
indicator("Single-color candles")
plotcandle(open, high, low, close)
```

To color them green or red, we can use the following code:

```
//@version=6
indicator("Example 2")
paletteColor = close >= open ? color.lime : color.red
plotbar(open, high, low, close, color = paletteColor)
```

Note that the color parameter accepts “series color” arguments, so constant values such as color.red, color.lime, "#FF9090", as well as expressions that calculate colors at runtime, as is done with the paletteColor variable here, will all work.

You can build bars or candles using values other than the actual OHLC values. For example you could calculate and plot smoothed candles using the following code, which also colors wicks depending on the position of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) relative to the smoothed close (c) of our indicator:

```
//@version=6
indicator("Smoothed candles", overlay = true)
lenInput = input.int(9)
smooth(source, length) =>
    ta.sma(source, length)
o = smooth(open, lenInput)
h = smooth(high, lenInput)
l = smooth(low, lenInput)
c = smooth(close, lenInput)
ourWickColor = close > c ? color.green : color.red
plotcandle(o, h, l, c, wickcolor = ourWickColor)
```

You may find it useful to plot OHLC values taken from a higher timeframe. You can, for example, plot daily bars on an intraday chart:

## Plotting candles with ​plotcandle()​ (cont. 1)

```
// NOTE: Use this script on an intraday chart.
//@version=6
indicator("Daily bars", behind_chart = false, overlay = true)

// Use gaps to return data only when the 1D timeframe completes, and to return `na` otherwise.
[o, h, l, c] = request.security(syminfo.tickerid, "D", [open, high, low, close], gaps = barmerge.gaps_on)

const color UP_COLOR = color.silver
const color DN_COLOR = color.blue
color wickColor = c >= o ? UP_COLOR : DN_COLOR
color bodyColor = c >= o ? color.new(UP_COLOR, 70) : color.new(DN_COLOR, 70)
// Plot candles on intraday timeframes,
// and when non `na` values are returned by `request.security()` because a HTF bar has completed.
plotcandle(timeframe.isintraday ? o : na, h, l, c, color = bodyColor, wickcolor = wickColor)
```
