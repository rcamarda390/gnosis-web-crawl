---
title: "Plots: Scale"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: Scale."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-12.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: Scale.

## Scale

Not all values can be plotted everywhere. Your script’s visual space is always bound by upper and lower limits that are dynamically adjusted with the values plotted. An [RSI](https://www.tradingview.com/support/solutions/43000502338) indicator will plot values between 0 and 100, which is why it is usually displayed in a distinct pane — or area — above or below the chart. If RSI values were plotted as an overlay on the chart, the effect would be to distort the symbol’s normal price scale, unless it just hapenned to be close to RSI’s 0 to 100 range. This shows an RSI signal line and a centerline at the 50 level, with the script running in a separate pane:

```
//@version=6
indicator("RSI")
myRSI = ta.rsi(close, 20)
bullColor = color.from_gradient(myRSI, 50, 80, color.new(color.lime, 70), color.new(color.lime, 0))
bearColor = color.from_gradient(myRSI, 20, 50, color.new(color.red,   0), color.new(color.red, 70))
myRSIColor = myRSI > 50 ? bullColor : bearColor
plot(myRSI, "RSI", myRSIColor, 3)
hline(50)
```

Note that the y axis of our script’s visual space is automatically sized using the range of values plotted, i.e., the values of RSI. See the page on [Colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) for more information on the [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.from_gradient) function used in the script.

If we try to plot the symbol’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values in the same space by adding the following line to our script:

```
plot(close)
```

This is what happens:

The chart is on the BTCUSD symbol, whose [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices are around 40000 during this period. Plotting values in the 40000 range makes our RSI plots in the 0 to 100 range indiscernible. The same distorted plots would occur if we placed the [RSI](https://www.tradingview.com/support/solutions/43000502338) indicator on the chart as an overlay.

## Merging two indicators

If you are planning to merge two signals in one script, first consider the scale of each. It is impossible, for example, to correctly plot an [RSI](https://www.tradingview.com/support/solutions/43000502338) and a [MACD](https://www.tradingview.com/support/solutions/43000502344) in the same script’s visual space because RSI has a fixed range (0 to 100) while MACD doesn’t, as it plots moving averages calculated on price.

If both your indicators used fixed ranges, you can shift the values of one of them so they do not overlap. We could, for example, plot both [RSI](https://www.tradingview.com/support/solutions/43000502338) (0 to 100) and the [True Strength Indicator (TSI)](https://www.tradingview.com/support/solutions/43000592290) (-100 to +100) by displacing one of them. Our strategy here will be to compress and shift the [TSI](https://www.tradingview.com/support/solutions/43000592290) values so they plot over [RSI](https://www.tradingview.com/support/solutions/43000502338):

```
//@version=6
indicator("RSI and TSI")
myRSI = ta.rsi(close, 20)
bullColor = color.from_gradient(myRSI, 50, 80, color.new(color.lime, 70), color.new(color.lime, 0))
bearColor = color.from_gradient(myRSI, 20, 50, color.new(color.red,   0), color.new(color.red, 70))
myRSIColor = myRSI > 50 ? bullColor : bearColor
plot(myRSI, "RSI", myRSIColor, 3)
hline(100)
hline(50)
hline(0)

// 1. Compress TSI's range from -100/100 to -50/50.
// 2. Shift it higher by 150, so its -50 min value becomes 100.
myTSI = 150 + (100 * ta.tsi(close, 13, 25) / 2)
plot(myTSI, "TSI", color.blue, 2)
plot(ta.ema(myTSI, 13), "TSI EMA", #FF006E)
hline(200)
hline(150)
```
