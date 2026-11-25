---
title: "Lines and boxes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-2.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes.

## Introduction

Pine Script® facilitates drawing lines, boxes, and other geometric formations from code using the [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), and [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) types. These types provide utility for programmatically drawing support and resistance levels, trend lines, price ranges, and other custom formations on a chart.

Unlike [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md), the flexibility of these types makes them particularly well-suited for visualizing current calculated data at virtually any available point on the chart, irrespective of the chart bar the script executes on.

[Lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), and [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) are objects, like [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md), and other special types. Scripts reference objects of these types using IDs, which act like pointers. As with other objects, [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), and [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) IDs are qualified as “series” values, and all functions that manage these objects accept “series” arguments.

TipUsing the types we discuss on this page often involves working with arrays, especially when creating [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) or managing active drawings on the chart. Therefore, we recommend reading and understanding the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) page to make the most of these drawing types in your scripts.

## Introduction (cont. 1)

Lines drawn by a script may be vertical, horizontal, or angled. Boxes are always rectangular. Polylines sequentially connect multiple vertical, horizontal, angled, or curved line segments. Although all of these drawing types have different characteristics, they do have some things in common:
- [Lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), and [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) can have coordinates at any available location on the chart, including ones at future times beyond the last chart bar.
- Objects of these types can use [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) instances to set their coordinates.
- The x-coordinates of each object can be bar index or time values, depending on their specified xloc property.
- Each object can have one of multiple predefined line styles.
- Scripts can call the functions that manage these objects from within the scopes of [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) and [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), allowing iterative and conditional control of their drawings.
