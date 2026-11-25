---
title: "Lines and boxes: Creating boxes (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Creating boxes (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-16.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Creating boxes (cont. 4).

## Creating boxes (cont. 4)

Specifies the formatting of the box’s text. Using [text.format_none](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_none) displays the text with no special formatting. This parameter also accepts the arguments [text.format_bold](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_bold) or [text.format_italic](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_italic). Using text.format_bold + text.format_italic applies both formats together to display text that is both bold and italicized. The default value is [text.format_none](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_none).

Let's write a simple script to display boxes on a chart. The example below draws a box projecting each bar's [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) values from the horizontal center of the current bar to the center of the next available bar.

On each bar, the script creates topLeft and bottomRight points via [chart.point.now()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.now) and [chart.point.from_index()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.from_index), then calls [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) to construct a new box and display it on the chart. It also highlights the background on the unconfirmed chart bar using [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) to indicate that it redraws that box until the bar's last update:

## Creating boxes (cont. 5)

```
//@version=6
indicator("Creating boxes demo", overlay = true)

//@variable The `chart.point` for the top-left corner of the box. Contains `index` and `time` information.
topLeft = chart.point.now(high)
//@variable The `chart.point` for the bottom-right corner of the box. Does not contain `time` information.
bottomRight = chart.point.from_index(bar_index + 1, low)

// Draw a box using the `topLeft` and `bottomRight` corner points. Uses the `index` fields as x-coordinates.
box.new(topLeft, bottomRight, color.purple, 2, bgcolor = color.new(color.gray, 70))

// Color the background on the unconfirmed bar.
bgcolor(barstate.isconfirmed ? na : color.new(color.orange, 70), title = "Unconfirmed bar highlight")
```

Note that:
- The bottomRight point's index field is one bar greater than the index in the topLeft. If the x-coordinates of the corners were equal, the script would draw a vertical line at the horizontal center of each bar, resembling the example in this page's [Creating lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section.
- Similar to [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), if the topLeft and bottomRight contained identical coordinates, the box wouldn't display on the chart since there would be no space between them to draw. However, its ID would still exist.
- This script only displays approximately the last 50 boxes on the chart, as we have not specified a max_boxes_count in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function call.
