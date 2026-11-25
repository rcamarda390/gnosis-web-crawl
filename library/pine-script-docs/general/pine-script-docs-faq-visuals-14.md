---
title: "Visuals: Using an array as a queue"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Using an array as a queue."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-15.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Using an array as a queue.

## Using an array as a queue

A more flexible method to keep only the last n number of drawings is to [use an array as a queue](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md). Each time the script adds a new element to the array, it removes the oldest element. This is possible because each element in an array has a unique index, and array indexes always begin at zero. If we remove element 0 from an array with several elements, the element that was at index 1 is now at index 0, the element at index 2 moves down to index 1, and so on.

The following example script uses this behavior to keep a queue of labels and a queue of vertical lines to a defined user-configurable length. We demonstrate two different methods of managing the size of arrays:
- For labels, we create an array of the correct size, and always remove the same number of objects as we add. This method is simpler, but it requires programmers to ensure that objects are always added and removed in the same quantities (for example, by using a function to add and remove elements).
- For lines, we create an empty array, append lines to it, and only delete the oldest element if the array exceeds the maximum size. This more robust method is especially suitable for larger arrays, because the size of the array becomes meaningful: it corresponds to the number of – for example – lines drawn on the chart.

## Using an array as a queue (cont. 1)

```
//@version=6
indicator("Limit drawings using arrays", overlay = true)
int drawingQtyInput      = input.int(5, "Quantity of drawings to show", minval = 0, maxval = 50)
int drawingIntervalInput = input.int(4, "Draw every n bars",            minval = 1, maxval = 10)

// Create a label array sized according to the user-selected quantity.
var array<label> labelsArray = array.new<label>(drawingQtyInput)
if bar_index % drawingIntervalInput == 0  // Every n bars
    // Draw a label and add it to the *end* of the array
    labelsArray.push(label.new(bar_index, high, str.tostring(high), style = label.style_label_down,
      color = color.new(chart.fg_color, 30), textcolor = chart.bg_color))
    // Remove the oldest label and delete it.
    label.delete(labelsArray.shift())

// Create an *empty* line array.
var array<line> linesArray = array.new<line>()
// Every n bars (offset -1 from the labels), draw a vertical line and add it to the *end* of the array.
if (bar_index + 1) % drawingIntervalInput == 0
    linesArray.push(line.new(bar_index, high, bar_index, low, color = chart.fg_color, extend = extend.both, width = 3))
// If the array is larger than the number of drawings to display, remove the oldest line and delete it.
if linesArray.size() > drawingQtyInput
    line.delete(linesArray.shift())
```

## Is it possible to draw geometric shapes?

Geometric shapes can illustrate patterns, mark zones of interest, or create other visual aids for technical analysis. Scripts can use two main methods for drawing shapes: [polylines](https://www.tradingview.com/pine-script-docs/concepts/lines-and-boxes/#polylines) and [lines](https://www.tradingview.com/pine-script-docs/concepts/lines-and-boxes/#lines).
