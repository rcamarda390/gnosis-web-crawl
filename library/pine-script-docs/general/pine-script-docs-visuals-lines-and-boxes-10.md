---
title: "Lines and boxes: Cloning lines"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Cloning lines."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-11.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Cloning lines.

## Cloning lines

Scripts can clone a line id and all its properties with the [line.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.copy) function. Any changes to the copied line instance do not affect the original.

For example, this script creates a horizontal line at the the bar's [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) price once every length bars, which it assigns to a mainLine variable. On all other bars, it creates a copiedLine using [line.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.copy) and calls line.set_*() functions to [modify](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) its properties. As we see below, altering the copiedLine does not affect the mainLine in any way:

```
//@version=6
indicator("Cloning lines demo", overlay = true, max_lines_count = 500)

//@variable The number of bars between each new mainLine assignment.
int length = input.int(20, "Length", 2, 500)

//@variable The first `chart.point` used by the `mainLine`. Contains `index` and `time` information.
firstPoint = chart.point.now(open)
//@variable The second `chart.point` used by the `mainLine`. Does not contain `time` information.
secondPoint = chart.point.from_index(bar_index + length, open)

//@variable A horizontal line drawn at the `open` price once every `length` bars.
var line mainLine = na

if bar_index % length == 0
    // Assign a new line to the `mainLine` that connects the `firstPoint` to the `secondPoint`.
    // This line uses the `index` fields from both points as x-coordinates.
    mainLine := line.new(firstPoint, secondPoint, color = color.purple, width = 2)

//@variable A copy of the `mainLine`. Changes to this line do not affect the original.
line copiedLine = line.copy(mainLine)

// Update the color, style, and second point of the `copiedLine`.
line.set_color(copiedLine, color.orange)
line.set_style(copiedLine, line.style_dotted)
line.set_second_point(copiedLine, chart.point.now(close))
```

## Cloning lines (cont. 1)

Note that:
- The index field of the secondPoint is length bars beyond the current [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index). Since the maximum x-coordinate allowed with [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index) is bar_index + 500, we've set the maxval of the length input to 500.

## Deleting lines

To delete a line drawn by a script, use the [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete) function. This function removes the line instance from the script and its drawing on the chart.

Deleting line instances is often handy when one wants to only keep a specific number of lines on the chart at any given time or conditionally remove drawings as a chart progresses.

For example, this script creates a horizontal line with the extend property set to [extend.right](https://www.tradingview.com/pine-script-reference/v6/#var_extend.right) whenever an RSI crosses its EMA.

The script stores all line IDs in a lines array that it [uses as a queue](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) to display only a specified number of lines on the chart. When the size of the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) exceeds the specified numberOfLines value, the script removes the array’s oldest line ID using [array.shift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.shift) and deletes it with [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete):
