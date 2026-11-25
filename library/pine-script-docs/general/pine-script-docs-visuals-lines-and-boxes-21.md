---
title: "Lines and boxes: Cloning boxes (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Cloning boxes (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-22.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Cloning boxes (cont. 1).

## Cloning boxes (cont. 1)

```
//@version=6
indicator("Cloning boxes demo", overlay = true, max_boxes_count = 500)

//@variable The number of bars between each new mainLine assignment.
int length = input.int(20, "Length", 2)

//@variable The `chart.point` for the top-left of the `originalBox`. Contains `time` and `index` information.
topLeft = chart.point.now(high)
//@variable The `chart.point` for the bottom-right of the `originalBox`. Does not contain `time` information.
bottomRight = chart.point.from_index(bar_index + 1, low)

//@variable A new box with `topLeft` and `bottomRight` corners on every `length` bars.
var box originalBox = na

//@variable Is teal when the bar is rising, maroon when it's falling.
color originalColor = close > open ? color.teal : color.maroon

if bar_index % length == 0
    // Assign a new box using the `topLeft` and `bottomRight` info to the `originalBox`.
    // This box uses the `index` fields from the points as x-coordinates.
    originalBox := box.new(topLeft, bottomRight, originalColor, 2, bgcolor = color.new(originalColor, 60))
else
    //@variable A clone of the `originalBox`.
    box copiedBox = box.copy(originalBox)
    // Modify the `copiedBox`. These changes do not affect the `originalBox`.
    box.set_top(copiedBox, high)
    box.set_bottom_right_point(copiedBox, bottomRight)
    box.set_border_color(copiedBox, color.gray)
    box.set_border_width(copiedBox, 1)
    box.set_bgcolor(copiedBox, na)
```

## Deleting boxes

To delete boxes drawn by a script, use [box.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.delete). As with *.delete() functions in other drawing namespaces, this function is handy for conditionally removing boxes or maintaining a specific number of boxes on the chart.

This example displays boxes representing periodic cumulative volume values. The script [creates](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) a new box ID and stores it in a boxes array once every length bars. If the array’s size exceeds the numberOfBoxes value, the script removes the oldest box from the array using [array.shift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.shift) and deletes it using [box.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.delete).

On other bars, it accumulates [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) over each period by [modifying](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) the top property of the last box in the boxes array. The script then uses [for loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) to find the highestTop of all the array's boxes and set the bgcolor of each box with a gradient color created using [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.from_gradient) based on its [box.get_top()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.get_top) value relative to the highestTop:
