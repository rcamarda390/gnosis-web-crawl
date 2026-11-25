---
title: "Lines and boxes: Deleting polylines (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Deleting polylines (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-31.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Deleting polylines (cont. 2).

## Deleting polylines (cont. 2)

Note that:
- We declared a MAX_POLYLINES_COUNT global variable with a constant value of 100. The script uses this constant as the max_polylines_count value in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function and the maxval of the numberOfSpirals input.
- As with our “N-sided polygons” example in the [previous section](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), we round the calculation of x-coordinates to the nearest integer since the index field of a [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) can only accept an [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) value.
- Despite the smooth appearance of the drawings, each polyline's points array only contains four [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) objects per spiral rotation. Since the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) call includes curved = true, each polyline uses smooth curves to connect their points, producing a visual approximation of the spiral's actual curvature.
- The width of each spiral is approximately 4 * math.pi * rotations * xScale, rounded to the nearest integer. We use this value in the newSpiral condition to space each drawing and prevent overlaps.

## Redrawing polylines

It may be desirable in some cases to change a polyline drawing throughout a script's execution. While the polyline.* namespace does not contain built-in setter functions, we can redraw polylines referenced by variables or [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) by deleting the existing polylines and assigning new instances with the desired changes.

The following example uses [polyline.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.delete) and [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) calls to update the value of a polyline variable.

This script draws closed polylines that connect the open, high, low, and close points of periods containing length bars. It creates a currentDrawing variable on the first bar and assigns a polyline reference to it on every chart bar. It uses the openPoint, highPoint, lowPoint, and closePoint variables to reference [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that track the period's developing OHLC values. As new values emerge, the script assigns new [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) objects to the variables, collects them in an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) using [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from), then creates a new polyline connecting the coordinates from the array’s points with [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new).

When the newPeriod condition is false (i.e., the current period is not complete), the script [deletes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) the polyline referenced by the currentDrawing variable before [creating a new one](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), resulting in a dynamic drawing that changes over the developing period:
