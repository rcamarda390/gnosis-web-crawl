---
title: "Lines and boxes: Reading box values (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Reading box values (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-21.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Reading box values (cont. 1).

## Reading box values (cont. 1)

```
//@version=6
indicator("Reading box values demo", "Nested boxes", overlay = true, max_boxes_count = 500)

//@variable The number of bars in the range calculation.
int length = input.int(10, "Length", 2, 500)
//@variable The number of nested boxes drawn on each period.
int numberOfBoxes = input.int(5, "Nested box count", 1)
//@variable The scale factor applied to each box.
float scaleFactor = input.float(1.6, "Scale factor", 1)

//@variable The initial box range.
float initialRange = scaleFactor * ta.sma(high - low, length)

if bar_index % length == 0
    //@variable The top-left `chart.point` for the initial box. Does not contain `time` information.
    topLeft = chart.point.from_index(bar_index, hl2 + initialRange / 2)
    //@variable The bottom-right `chart.point` for the initial box. Does not contain `time` information.
    bottomRight = chart.point.from_index(bar_index + length, hl2 - initialRange / 2)

    // Calculate border and fill colors of the boxes.
    borderColor = color.rgb(math.random(100, 255), math.random(0, 100), math.random(100, 255))
    bgColor = color.new(borderColor, math.max(100 * (1 - 1/numberOfBoxes), 90))

    // Draw a new box using the `topLeft` and `bottomRight` points. Uses their `index` fields as x-coordinates.
    box.new(topLeft, bottomRight, borderColor, 2, bgcolor = bgColor)

    if numberOfBoxes > 1
        // Loop to create additional boxes.
        for i = 1 to numberOfBoxes - 1
            //@variable The last box drawn by the script.
            box lastBoxDrawn = box.all.last()

            //@variable The top price of the last box.
            float top = box.get_top(lastBoxDrawn)
            //@variable The bottom price of the last box.
            float bottom = box.get_bottom(lastBoxDrawn)

            //@variable The scaled range of the new box.
            float newRange = scaleFactor * (top - bottom) * 0.5

            // Update the `price` fields of the `topLeft` and `bottomRight` points.
            // This does not affect the coordinates of previous boxes.
            topLeft.price     := hl2 + newRange
            bottomRight.price := hl2 - newRange

            // Draw a new box using the updated `topLeft` and `bottomRight` points.
            box.new(topLeft, bottomRight, borderColor, 2, bgcolor = bgColor)
```

## Reading box values (cont. 2)

Note that:
- The [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function call uses max_boxes_count = 500, meaning the script can display up to 500 boxes on the chart.
- Each drawing has a right index length bars beyond the left index. Since the x-coordinates of these drawings can be up to 500 bars into the future, we've set the maxval of the length input to 500.
- On each new period, the script uses randomized [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) values for the border_color and bgcolor of the boxes.
- Each [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) call copies the coordinates from the [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) objects assigned to the topLeft and bottomRight variables, which is why the script can modify their price fields on each loop iteration without affecting the other boxes.

## Cloning boxes

To clone a specific box id, use [box.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.copy). This function copies the box and its properties. Any changes to the copied box do not affect the original.

For example, this script declares an originalBox variable on the first bar and assigns a new box reference to it once every length bars. On other bars, it uses [box.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.copy) to create a copy of the box, assigns that copy to the copiedBox variable, then calls box.set_*() functions to [modify](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) the copy’s properties. As shown on the chart below, changes to the copied box do not modify the box referenced by originalBox:
