---
title: "Lines and boxes: Polylines"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Polylines."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-24.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Polylines.

## Polylines

Pine Script polylines are advanced drawings that sequentially connect the coordinates from an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) instances using straight or curved line segments.

These powerful drawings can connect up to 10,000 points at any available location on the chart, allowing scripts to draw custom series, polygons, and other complex geometric formations that are otherwise difficult or impossible to draw using [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) or [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) objects.

The polyline.* namespace features the following built-ins for creating and managing [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) objects:
- The [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) function creates a new polyline instance.
- The [polyline.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.delete) function deletes an existing polyline instance.
- The [polyline.all](https://www.tradingview.com/pine-script-reference/v6/#var_polyline.all) variable references a read-only [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing the IDs of all polylines displayed by the script. The array’s size depends on the max_polylines_count of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement and the number of polylines drawn by the script.

## Polylines (cont. 1)

Unlike [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) or [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), polylines do not have functions for modification or reading their properties. To redraw a polyline on the chart, one can delete the existing instance and create a new polyline with the desired changes.

## Creating polylines

The [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) function creates a new [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) instance to display on the chart. It has the following signature:

```

polyline.new(points, curved, closed, xloc, line_color, fill_color, line_style, line_width, force_overlay) → series polyline
```

The following eight parameters affect the behavior of a polyline drawing:

points

Accepts an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) objects that determine the coordinates of each point in the polyline. The drawing connects the coordinates from each element in the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) sequentially, starting from the first. Whether the polyline uses the index or time field from each [chart point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) for its x-coordinates depends on the xloc value in the function call.

curved

Specifies whether the drawing uses curved line segments to connect each [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) in the points array. The default value is false, meaning it uses straight line segments.

closed

Controls whether the polyline will connect the last [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) in the points array to the first, forming a closed polyline. The default value is false.

xloc
