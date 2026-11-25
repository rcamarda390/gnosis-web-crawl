---
title: "Type system: Reference types (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Reference types (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-21.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Reference types (cont. 5).

## Reference types (cont. 5)

For detailed information about lines, boxes, and polylines, see the [Lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) page. To learn more about tables and labels, see the [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) page and the [Labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) section of the [Text and shapes](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) page.

#### Chart points

The [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) type is a special type that scripts use to generate chart points. Chart points are objects that contain chart coordinates. Scripts use information from these objects to position [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), and [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) on the chart.

Objects of the [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) type contain three fields: time, index, and price. The time and index fields both represent horizontal locations (x-coordinates). The price field represents the vertical location (y-coordinate). Whether a drawing instance uses the time or index field from a chart point as an x-coordinate depends on the drawing’s xloc property. By default, drawings use the index field from a chart point and ignore the time field.

## Reference types (cont. 6)

Multiple functions in the chart.point namespace create chart points:
- The [chart.point.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.new) function creates a new chart point containing specified time, index, and price values.
- The [chart.point.now()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.now) function creates a chart point with a specified price value. The object’s time and index field automatically contain the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) and [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) values from the bar on which the function call occurs.
- The [chart.point.from_index()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.from_index) function creates a chart point with only specified price and index values. The time field of the created object is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). Therefore, all chart points from this function are intended for use with drawings whose xloc property is [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_index).
- The [chart.point.from_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.from_time) function creates a chart point with only specified price and time values. The index field of the created object is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). Therefore, all chart points from this function are intended for use with drawings whose xloc property is [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_time).
- The [chart.point.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.copy) function creates a new chart point with the same time, index, and price values as the one referenced by the specified id argument.
