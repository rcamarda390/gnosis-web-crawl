---
title: "Overview"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-2.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview.

## Introduction

Well-designed visuals make indicators and strategies easier to use and less cluttered. Each visual element presents data differently:
- [Plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) include all plot*() functions, horizontal levels, background and bar coloring, and fills.
- [Drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) include lines, polylines, linefills, boxes, labels, and tables.

Scripts can configure where and how the visual elements appear by using the [script-wide visual settings](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md).

By understanding [when to use](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) each tool effectively, programmers can pick the best visual for the task to make the most of the power of Pine Script®.

NoteUsers can draw directly on TradingView charts using the [Drawing Tools](https://www.tradingview.com/support/solutions/43000703396-drawing-tools-available-on-tradingview/). While such drawings might sometimes resemble visuals created by Pine scripts, they are unrelated entities. Pine scripts cannot interact with drawing tools from the chart interface, and cursor actions do not modify Pine drawing objects.

This page describes plots and drawings, and what their differences are. It includes all the available visual constructs and examples of their use in built-in indicators (for more details about a specific visual element, refer to its User Manual page).

## Script-wide visual settings

Some visual settings control how all of the script’s outputs collectively appear on the chart, regardless of their individual properties. These script-wide visual settings are parameters in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

## ​overlay​

The overlay parameter controls whether the script’s outputs appear in the main pane or a separate pane. By default, its value is false, so adding a script to the chart displays its visual outputs in a separate pane to the main chart series.

Whereas the overlay parameter affects the script as a whole, the force_overlay parameter controls the pane location for individual elements. Using force_overlay = true displays the specified element in the main pane, even if the script’s overlay argument is false. This allows a script occupying a separate pane to overlay only some visuals on the main chart. The force_overlay parameter is available for all plot*() functions, [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor), and all drawing *.new() constructor functions ([box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new), [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new), etc.).

For example, the built-in [Seasonality](https://www.tradingview.com/support/solutions/43000723025-seasonality/) indicator uses overlay = false to display in a separate pane, where it displays its primary visual of a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md), but draws [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) on the main chart with force_overlay = true:

## ​scale​

A script’s scale parameter specifies the y-axis scale that its pane visuals use. By default, scripts overlayed in the main pane use the existing chart scale ([scale.none](https://www.tradingview.com/pine-script-reference/v6/#const_scale.none)). Specifying a [scale.right](https://www.tradingview.com/pine-script-reference/v6/#const_scale.right) or [scale.left](https://www.tradingview.com/pine-script-reference/v6/#const_scale.left) argument in overlayed scripts generates a new scale distinct from the main chart’s price scale. Scripts displaying in a separate pane generate their own scale by default, which they can also set to the left or right position. For instance, this image shows an overlayed indicator using a distinct right-side scale, and a separate pane indicator using a left-side scale:
