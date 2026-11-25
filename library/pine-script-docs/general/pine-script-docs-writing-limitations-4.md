---
title: "Limitations: Line, box, polyline, and label limits"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/limitations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Limitations: Line, box, polyline, and label limits."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-5.md
---

# Limitations

> Source: https://www.tradingview.com/pine-script-docs/writing/limitations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Limitations: Line, box, polyline, and label limits.

## Line, box, polyline, and label limits

Contrary to [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md), which can cover the chart's entire dataset, scripts will only show the last 50 [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), and [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) on the chart by default. One can increase the maximum number for each of these [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) via the max_lines_count, max_boxes_count, max_polylines_count, and max_labels_count parameters of the script's [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. The maximum number of [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), and [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) IDs is 500, and the maximum number of [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) IDs is 100.

In this example, we set the maximum number of recent labels shown on the chart to 100:

```
//@version=6
indicator("Label limits example", max_labels_count = 100, overlay = true)
label.new(bar_index, high, str.tostring(high, format.mintick))
```

It's important to note when setting any of a drawing object's properties to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) that its ID still exists and thus contributes to a script's drawing totals. To demonstrate this behavior, the following script draws a “Buy” and “Sell” [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on each bar, with x values determined by the longCondition and shortCondition variables.

## Line, box, polyline, and label limits (cont. 1)

The “Buy” label's x value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) when the bar index is even, and the “Sell” label's x value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) when the bar index is odd. Although the max_labels_count is 10 in this example, we can see that the script displays fewer than 10 [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) on the chart since the ones with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values also count toward the total:

```
//@version=6

// Approximate maximum number of label drawings
MAX_LABELS = 10

indicator("labels with na", overlay = false, max_labels_count = MAX_LABELS)

// Add background color for the last MAX_LABELS bars.
bgcolor(bar_index > last_bar_index - MAX_LABELS ? color.new(color.green, 80) : na)

longCondition =  bar_index % 2 != 0
shortCondition = bar_index % 2 == 0

// Add "Buy" and "Sell" labels on each new bar.
label.new(longCondition ? bar_index : na,  0, text = "Buy", color = color.new(color.green, 0), style = label.style_label_up)
label.new(shortCondition ? bar_index : na, 0, text = "Sell", color = color.new(color.red, 0), style = label.style_label_down)

plot(longCondition  ? 1 : 0)
plot(shortCondition ? 1 : 0)
```

To display the desired number of labels, we must eliminate label drawings we don't want to show rather than setting their properties to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). The example below uses an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure to conditionally draw the “Buy” and “Sell” labels, preventing the script from creating new label IDs when it isn't necessary:
