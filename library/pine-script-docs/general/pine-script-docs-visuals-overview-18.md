---
title: "Overview: Linefills"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Linefills."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-19.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Linefills.

## Linefills

A [linefill](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) is a [drawing object](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), unlike the [fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) for plots and horizontal levels. Calling the [linefill.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_linefill.new) function instantiates an object of type “linefill”. Scripts can store linefill objects and manipulate them with functions, e.g., to set the associated fill color or retrieve the pair of lines.

Similar to plot fills, linefills are useful for highlighting regions of interest, like calculated channels or trend zones, between two lines on the chart. For example, the built-in [Linear Regression](https://www.tradingview.com/support/solutions/43000644936-linear-regression/) indicator uses two linefills between its baseline and its support and resistance lines, which signify the expected price movement ranges. Highlighting the upper and lower channels can make it easier to visually register the price reversal signals:

The exact dimensions occupied by a linefill object are defined by the pair of lines it’s attached to. Moving one line farther away, for example, automatically widens the attached linefill. Only one linefill instance can exist between a pair of lines, and it covers only the common space between them. If a pair of lines both extend in the same direction, the linefill can also extend infinitely, as seen in the [Auto Pitchfork](https://www.tradingview.com/support/solutions/43000657911-auto-pitchfork/) indicator:

Linefills can fill the space only between two “line” objects. For [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) function has a fill_color parameter to fill the polyline drawing’s closed space.

## Boxes

Scripts can use [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) to create custom rectangle drawings on the chart. Like other [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), a box is a flexible object type, not a series visual, so a script can draw multiple boxes on the same bar, and can set box coordinates at any allowed chart locations ahead or behind the current bar.

Programmers can specify box coordinates using either two diagonal corner points or all four edges of the box, and can define the x-coordinates using [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) or [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) values.

Boxes can be useful for highlighting chart areas of interest, showing price ranges, or visually grouping bars. For example, the built-in [Multi-time period charts](https://www.tradingview.com/support/solutions/43000502591-multi-time-period-charts/) indicator overlays boxes on the current chart to visualize the corresponding higher timeframe candles:

Boxes can also display text as part of their drawings, as shown in the [Seasonality](https://www.tradingview.com/support/solutions/43000723025-seasonality/) indicator below. Scripts can customize a box’s [text formatting](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), alignment, and wrapping, with auto-scaling and auto-wrapping options available to design boxes that are responsive to a user’s chart adjustments:
