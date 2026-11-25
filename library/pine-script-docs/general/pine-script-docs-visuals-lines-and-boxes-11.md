---
title: "Lines and boxes: Deleting lines (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Deleting lines (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-12.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Deleting lines (cont. 1).

## Deleting lines (cont. 1)

```
//@version=6

//@variable The maximum number of lines allowed on the chart.
const int MAX_LINES_COUNT = 500

indicator("Deleting lines demo", "RSI cross levels", max_lines_count = MAX_LINES_COUNT)

//@variable The length of the RSI.
int rsiLength = input.int(14, "RSI length", 2)
//@variable The length of the RSI's EMA.
int emaLength = input.int(28, "RSI average length", 2)
//@variable The maximum number of lines to keep on the chart.
int numberOfLines = input.int(20, "Lines on the chart", 0, MAX_LINES_COUNT)

//@variable An array containing the IDs of lines on the chart.
var array<line> lines = array.new<line>()

//@variable An `rsiLength` RSI of `close`.
float rsi = ta.rsi(close, rsiLength)
//@variable A `maLength` EMA of the `rsi`.
float rsiMA = ta.ema(rsi, emaLength)

if ta.cross(rsi, rsiMA)
    //@variable The color of the horizontal line.
    color lineColor = rsi > rsiMA ? color.green : color.red
    // Draw a new horizontal line. Uses the default `xloc.bar_index`.
    newLine = line.new(bar_index, rsiMA, bar_index + 1, rsiMA, extend = extend.right, color = lineColor, width = 2)
    // Push the `newLine` into the `lines` array.
    lines.push(newLine)
    // Delete the oldest line when the size of the array exceeds the specified `numberOfLines`.
    if array.size(lines) > numberOfLines
        line.delete(lines.shift())

// Plot the `rsi` and `rsiMA`.
plot(rsi, "RSI", color.new(color.blue, 40))
plot(rsiMA, "EMA of RSI", color.new(color.gray, 30))
```

## Deleting lines (cont. 2)

Note that:
- We declared a MAX_LINES_COUNT variable with the “const int” qualified type, which the script uses as the max_lines_count in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function and the maxval of the [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) assigned to the numberOfLines variable.
- This example uses the second overload of the [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) function, which specifies x1, y1, x2, and y2 coordinates independently.

## Filling the space between lines

Scripts can fill the space between two [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) drawings by creating a [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) object that references them with the [linefill.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_linefill.new) function. Linefills automatically determine their fill boundaries using the properties from the line1 and line2 IDs that they reference.

For example, this script calculates a simple linear regression channel. On the first chart bar, the script declares the basisLine, upperLine, and lowerLine variables to reference the channel's [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) IDs, then it makes two [linefill.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_linefill.new) calls to create [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) objects that fill the upper and lower portions of the channel. The first [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) fills the space between the basisLine and the upperLine, and the second fills the space between the basisLine and lowerLine.

The script updates the coordinates of the lines across subsequent bars. However, notice that the script never needs to update the linefills declared on the first bar. They automatically update their fill regions based on the coordinates of their assigned lines:
