---
title: "Overview: Lines and polylines"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Lines and polylines."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-17.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Lines and polylines.

## Lines and polylines

Scripts can draw [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) to visually connect any two points on the chart horizontally, vertically, or diagonally.

Like other [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), lines are independent from the main series, so scripts can draw them at any available chart locations from any bar.

Programmers can specify a line’s start and end coordinates using any of the following:
- A [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) x-coordinate and price y-coordinate.
- A [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) x-coordinate and price y-coordinate.
- A [chart point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) object, where the x-coordinate is a bar index or time value.

Lines can also extend to the left or right of the chart, like those used in the built-in [Auto Fib Extension](https://www.tradingview.com/support/solutions/43000612397-auto-fib-extension/) indicator to visualize projected price levels:

Scripts can specify line coordinates at dynamic offsets from the bars on which they’re calculated, to draw lines at varying lengths and distances. For instance, the built-in [Zig Zag](https://www.tradingview.com/support/solutions/43000591664-zig-zag/) indicator draws straight, angled lines to connect calculated high and low pivots alternatingly across the chart, connecting the last leg to the last available bar. The indicator confirms a point as a high/low pivot only when the price reverses by a specified percentage over time. Therefore, it always draws its lines into the past from a different bar than that of the pivot point, and the number of bars between two sequential pivots is not predictable or consistent:

## Lines and polylines (cont. 1)

While a [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) object can connect only two points with a straight line, a [polyline](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) can connect multiple points on the chart consecutively to create a straight or curved line drawing. A polyline uses an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) of [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to set the coordinates of its sequential line segments, which can contain up to 10,000 chart points.

Polylines can create more complex graphic formations than lines or [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md). A script can connect chart points together with [closed polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) to draw polygons, or leave them open-ended to draw geometric series across the chart. Scripts can also use open-ended, curved polylines to draw chart patterns like the [Cup and Handle](https://www.tradingview.com/support/solutions/43000732556-chart-pattern-cup-and-handle/) pattern, which identifies a U-shape price trend that is difficult to produce with other drawing visuals:

A script can replicate the visuals made by drawing several sequential [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) objects with just one [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) object instead. Using polylines can thus help a script to stay under the [limits](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) for the total number of lines.

## Lines and polylines (cont. 2)

For example, we can use a simplified version of the [Zig Zag](https://www.tradingview.com/support/solutions/43000591664-zig-zag/) indicator’s logic to illustrate this. Here, we use one polyline drawing to connect pivot points across the chart. The script stores the high and low pivots together in one [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) array, and creates the [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) object only on the last confirmed historical bar, using [barstate.islastconfirmedhistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islastconfirmedhistory), drawing it retrospectively across the chart:
