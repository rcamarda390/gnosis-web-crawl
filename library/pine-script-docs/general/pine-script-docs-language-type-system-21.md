---
title: "Type system: Reference types (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Reference types (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-22.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Reference types (cont. 7).

## Reference types (cont. 7)

The following script draws a new line from the previous bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) value to the current bar’s [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) value on each execution. It also displays labels at both points of the line. The script sets the coordinates of the [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) and [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) drawings using data from chart points created by the [chart.point.from_index()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.from_index) and [chart.point.now()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.now) functions:

## Reference types (cont. 8)

```
//@version=6
indicator("Chart points demo", overlay = true)

//@variable References a chart point containing the previous bar's `bar_index` and `high` values.
firstPoint = chart.point.from_index(bar_index - 1, high[1])
//@variable References a chart point containing the current bar's `bar_index`, `time`, and `low` values.
chart.point secondPoint = chart.point.now(low)

//@variable References a line connecting the coordinates from the objects referenced by `firstPoint` and `secondPoint`.
line myLine = line.new(firstPoint, secondPoint, color = color.purple, width = 3)

// Draw a label at the `index` and `price` coordinates of the chart point referenced by `firstPoint`.
// The label displays a string representing the first chart point's `price` value.
label.new(
     firstPoint, str.tostring(firstPoint.price), color = color.green,
     style = label.style_label_down, textcolor = color.white
 )

// Draw a label at the `index` and `price` coordinates of the chart point referenced by `secondPoint`.
// The label displays a string representing the second chart point's `price` value.
label.new(
     secondPoint, str.tostring(secondPoint.price), color = color.red,
     style = label.style_label_up, textcolor = color.white
 )
```

Refer to the [Lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) page for additional examples of using chart points.

#### footprint and volume_row

## Reference types (cont. 9)

The [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) and [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) types are special data types that scripts use when requesting [volume footprint](https://www.tradingview.com/support/solutions/43000726164-volume-footprint-charts-a-complete-guide/) information with the [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function. An object of the [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) type stores the available volume footprint data for a specific bar. A [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) object stores the data for an individual row within a bar’s volume footprint.

The only way to create objects of the [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) type is by calling the [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function. A call to the function returns either the reference (ID) of a [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object that contains the retrieved volume footprint data for the current bar, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if no footprint data is available.

Scripts can use [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) IDs in calls to the functions from the footprint namespace to retrieve the calculated volume footprint data. Each function has an id parameter that requires a non-na ID of the [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) type.
