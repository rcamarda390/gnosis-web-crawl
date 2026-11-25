---
title: "Visuals: Using bar_index"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Using bar_index."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-13.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Using bar_index.

## Using bar_index

The [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) built-in variable represents the sequential number of the current bar, starting from zero for the first bar in the chart history and incrementing by 1 for each subsequent bar. Drawing objects with their xloc parameter set to [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index) can use a bar_index as their x coordinates. If the xloc parameter is not specified, it defaults to [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index).

To project a certain number of bars into the future or past, simply add or subtract that number from the current [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index). For instance, bar_index + 20 positions the object 20 bars into the future.

NoticeScripts can position drawings a [maximum of 500 bars](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) into the future or [10,000 bars into the past](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) using this method.

The following example script draws lines and labels on the most recent pivot high and low, and extends the lines into the future beyond the last bar:

## Using bar_index (cont. 1)

```
//@version=6
indicator("Draw into the future", overlay = true)

int offsetInput    = input.int(10, "Offset bars", maxval = 500)
int pivotLengthInput = input.int(20, "Pivot lookback/look forward",  minval = 2)

// Initialize the drwaing objects.
var line  hiLine  = line.new( na, na, na, na, color = chart.fg_color, style = line.style_dotted)
var line  loLine  = line.new( na, na, na, na, color = chart.fg_color, style = line.style_dotted)
var label hiLabel = label.new(na, na, na, color = color(na), textcolor = chart.fg_color, style = label.style_label_left)
var label loLabel = label.new(na, na, na, color = color(na), textcolor = chart.fg_color, style = label.style_label_left)

// Calculate the pivots on every bar.
float pivotHighPrice = ta.pivothigh(pivotLengthInput, pivotLengthInput)
float pivotLowPrice = ta.pivotlow(pivotLengthInput,  pivotLengthInput)

// Update the drawings when we get a pivot.
if not na(pivotHighPrice)
    line.set_xy1(hiLine, bar_index - pivotLengthInput, pivotHighPrice), line.set_y2(hiLine, pivotHighPrice)
    label.set_y(hiLabel, pivotHighPrice)
    label.set_text(hiLabel, str.tostring(pivotHighPrice, format.mintick))
if not na(pivotLowPrice)
    line.set_xy1(loLine, bar_index - pivotLengthInput, pivotLowPrice), line.set_y2(loLine, pivotLowPrice)
    label.set_y(loLabel, pivotLowPrice)
    label.set_text(loLabel, str.tostring(pivotLowPrice, format.mintick))

// Update the position of the labels and the right end of the lines on the last bar.
if barstate.islast
    hiLine.set_x2(bar_index + offsetInput)
    loLine.set_x2(bar_index + offsetInput)
    hiLabel.set_x(bar_index + offsetInput)
    loLabel.set_x(bar_index + offsetInput)
```

## Using bar_index (cont. 2)

Note that:
- We update the properties of the drawings each time we get a pivot. In this section, we call the setting functions for the lines and labels in the normal way.
- On the last bar of the dataset, we adjust the x2 point of both lines and the x point of the labels to extend into the future by the user-defined offset amount. In this section, for demonstration purposes, we call the same setting functions as [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) by using dot notation syntax.
