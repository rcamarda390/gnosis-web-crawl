---
title: "Debugging: Debugging collections (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Debugging collections (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-35.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-37.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Debugging collections (cont. 5).

## Debugging collections (cont. 5)

When a script creates [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), it automatically maintains an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing each active label’s reference. Programmers can access this array using the [label.all](https://www.tradingview.com/pine-script-reference/v6/#var_label.all) variable, and thus inspect each individual label’s properties on any bar.

In the version below, the script executes a [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call to display the current [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) and the size of the [label.all](https://www.tradingview.com/pine-script-reference/v6/#var_label.all) array for the latest bar. Then, it iterates through the array with a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop. On each iteration, the script calls [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) to log formatted text containing the array index and the corresponding label’s x, y, and text properties. Additionally, the script plots the oldest and newest active labels’ y-coordinates on each bar:

## Debugging collections (cont. 6)

```
//@version=6
indicator("Inspecting individual elements demo")

//@variable The number of bars in the calculation.
int lengthInput = input.int(20, "Length", 2)

//@variable The change in price across `lengthInput` - 1 bars.
float priceChange = ta.change(close, lengthInput - 1)
//@variable The total `close` range over `lengthInput` bars.
float priceRange = ta.range(close, lengthInput)

//@variable The ratio of the `priceChange` to the `priceRange`.
float osc = priceChange / priceRange

//@variable Teal if `osc` is positive, maroon otherwise.
color oscColor = osc > 0 ? color.teal : color.maroon

// Draw a label at the current bar's `bar_index` and `close` displaying `priceChange` when `osc` is 1 or -1.
if math.abs(osc) == 1
    string labelText = str.format("priceChange: {0,number,#.####}", priceChange)
    label.new(bar_index, close, labelText, color = oscColor, textcolor = color.white, force_overlay = true)

// Plot the `osc` using the `oscColor`.
plot(osc, "Oscillator", oscColor, 1, plot.style_area)

// On the first or last tick of the latest bar, inspect all labels on the chart.
if barstate.islast and (barstate.isnew or barstate.isconfirmed)
    // Log a message containing the current `bar_index` and `label.all.size()`.
    log.info("Current bar: {0,number,#}, Active labels: {1}", bar_index, label.all.size())
    // Loop through the `label.all` array.
    for [i, lbl] in label.all
        // Log a message containing the array index (`i`) and the label's `x`, `y`, and `text` properties.
        log.info(
             "{0}, x: {1,number,#}, y: {2,number,#.#####}, text: {3}", i, lbl.get_x(), lbl.get_y(), lbl.get_text()
         )

// Initialize variables for the oldest and newest active labels.
label oldestLabel = na
label newestLabel = na
// Reassign the variables to the first and last labels in `label.all` when the array is not empty.
if label.all.size() > 0
    oldestLabel := label.all.first()
    newestLabel := label.all.last()

// Plot the y-coordinate history of the `oldestLabel` and `newestLabel`.
plot(label.get_y(oldestLabel), "oldestLabel y-coordinate", color.fuchsia, force_overlay = true)
plot(label.get_y(newestLabel), "newestLabel y-coordinate", color.aqua,    force_overlay = true)
```
