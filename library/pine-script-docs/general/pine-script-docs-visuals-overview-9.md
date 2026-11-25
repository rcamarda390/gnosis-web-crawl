---
title: "Overview: Limitations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Limitations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-10.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Limitations.

## Limitations

There are [limits](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) to the total number of drawing visuals a script can display on the chart. A single script instance can draw a maximum of approximately 500 lines, boxes, and labels, and a maximum of 100 polylines. If the number of drawings exceeds the limit, a garbage collection mechanism deletes the oldest drawings to keep only the most recent visuals on the chart.

The max_lines_count, max_boxes_count, max_labels_count, and max_polylines_count parameters in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement control the total number of drawings the script can display for each object type. The default value for each max_*_count parameter is 50, so if a script does not specify this parameter, it displays the 50 most recent drawings of each type.

Most drawing types have x and y coordinates, so drawing objects move as the user scrolls the chart or zooms in or out. The only exception is tables, which are anchored to one of nine fixed positions in the pane itself. See the [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) section below for more details about their unique characteristics.

The leftmost (earliest) x coordinate of a drawing object can be no more than approximately 9999 bars before or 500 bars after the bar on which the script draws it. See [this entry](by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md) in the [Techniques](by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md) FAQ to learn how to work around this issue.

## Limitations (cont. 1)

Unlike plots, Pine drawings do not have [external uses](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) like creating alerts or exporting data.

## Z-index

All visual elements on the chart occupy a position along the z-axis, meaning that some elements appear on top of others. The z-index is a value that represents the relative position of elements on the z-axis. Elements with a higher z-index appear on top of elements with a lower z-index.

Pine elements are divided into z-index groups based on their visual type. Each group has its own position in the z-space, and within the same group, elements created last in the script’s logic appear on top of other elements from the same group.

This list orders the visual element groups by ascending z-index, i.e., background colors are always at the bottom of z-space, and tables always appear on top of all other elements:
1. Background colors
1. Fills
1. Plots
1. Horizontal levels
1. Linefills
1. Lines
1. Boxes
1. Labels
1. Tables

An element cannot be placed outside the region of z-space that its group occupies – for example, a plot can never appear on top of a table, because tables have the highest z-index. The sole exception to this rule is that programmers can choose to arrange plot*(), [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline), and [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) visuals (and only these types of visuals) in z-space in the order in which they appear in the script, by using explicit_plot_zorder = true in [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statements.

## When to use

Knowing the strengths of each type of visual element, and how they compare to each other, helps programmers develop efficient scripts that look good. The sections below describe some useful features of each visual element and spotlight a few built-in use cases. For more details about a specific visual element, refer to its User Manual page.
