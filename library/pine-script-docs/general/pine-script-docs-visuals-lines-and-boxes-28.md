---
title: "Lines and boxes: Deleting polylines"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Deleting polylines."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-29.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Deleting polylines.

## Deleting polylines

To delete a specific polyline, use [polyline.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.delete). This function removes the [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) object from the script and its drawing on the chart.

As with other drawing objects, we can use [polyline.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.delete) to maintain a specific number of polyline drawings or conditionally remove drawings from a chart.

For example, the script below periodically draws approximate arithmetic spirals and stores their polyline references in an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array), which it [uses as a queue](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) to manage the number of drawings it displays.

When the newSpiral condition occurs, the script creates a points array and adds [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) within a [for loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md). On each loop iteration, it calls the spiralPoint() [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) to create a new [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) containing stepped values from an elliptical path that grows with respect to the angle value. The script then creates a randomly colored curved polyline connecting the coordinates from the points and pushes its reference into the polylines array.

When the array’s size exceeds the numberOfSpirals value, the script removes the oldest polyline reference using [array.shift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.shift) and deletes the object using [polyline.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.delete):
