---
title: "Other timeframes and data: ​request.footprint()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.footprint()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-70.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-72.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.footprint()​ (cont. 2).

## ​request.footprint()​ (cont. 2)

Scripts can use any returned [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) ID that is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) in calls to the built-in footprint.*() functions to retrieve data from a bar’s volume footprint.

For example, the following script calls [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) on each bar to request the ID of a [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object that contains the bar’s volume footprint data. If the requested data is available, the script then uses the returned ID in calls to four footprint.*() functions – [footprint.total_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.total_volume), [footprint.buy_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.buy_volume), [footprint.sell_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.sell_volume), and [footprint.delta()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.delta) – to retrieve the footprint’s total volume, total “buy” and “sell” volume, and overall volume delta.

The script plots the “buy” volume, the negative “sell” volume, and the volume delta as columns for visual comparison. It also displays a color-coded [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) at each bar’s high price to indicate whether the bar’s “buy” volume exceeds its “sell” volume or vice versa. Hovering over a label reveals a tooltip that shows the corresponding bar’s total volume and volume delta:

## ​request.footprint()​ (cont. 3)

```
//@version=6
indicator("Requesting volume footprint data demo", max_labels_count = 500)

//@variable The number of ticks to use as the price interval for each footprint row.
int numTicksInput = input.int(100, "Ticks per footprint row", minval = 1)

//@variable References a `footprint` object for the current bar, or holds `na` if no footprint data is available.
footprint reqFootprint = request.footprint(numTicksInput)
//@variable Is `true` if the requested `footprint` ID is not `na`, and `false` otherwise.
bool hasFootprint = not na(reqFootprint)

// Retrieve the bar's total, "buy", and "sell" volume sums and overall volume delta from the `footprint` object.
float totalVolume = hasFootprint ? footprint.total_volume(reqFootprint) : na
float buyVolume   = hasFootprint ? footprint.buy_volume(reqFootprint)   : na
float sellVolume  = hasFootprint ? footprint.sell_volume(reqFootprint)  : na
float deltaVolume = hasFootprint ? footprint.delta(reqFootprint)        : na

// Plot the total "buy" and "sell" volume as bidirectional columns, where "buy" volume increases in the
// positive direction (upward plot), and "sell" volume increases in the negative direction (downward plot).
plot(buyVolume,       "Total buy volume",  #6eb21c, style = plot.style_columns)
plot(sellVolume * -1, "Total sell volume", #b21c2b, style = plot.style_columns)
// Plot bar's volume delta on top of the bidirectional columns to show the difference between "buy" and "sell" volume.
plot(deltaVolume, "Volume delta", #e8a93c, style = plot.style_columns)
hline(0, "Zero line", #d6d6d8, hline.style_solid)

// Draw a label at the bar's high. The label is green if the volume delta is positive or zero, and red otherwise.
// The label includes a tooltip that shows the bar's total volume and volume delta.
label.new(
    bar_index, high, color = deltaVolume >= 0 ? #6eb21c : #b21c2b, size = 14,
    tooltip = str.format("Total volume: \t{0}\nVolume delta: \t{1}", totalVolume, deltaVolume), force_overlay = true
)
```
