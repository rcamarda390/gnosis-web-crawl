---
title: "Overview: Labels"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Labels."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-20.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Labels.

## Labels

[Labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) are drawing objects that can display dynamic text on the chart. They accept “series string” arguments, so they can use changeable text values that aren’t known at the start of execution, like [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) or conditionally-calculated expressions, unlike the text displayed by [plotshape() and plotchar()](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md).

Scripts can manage labels in local scopes and draw them at historical or future positions, like other [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md). Each label’s position is anchored to the chart’s x and y scales at a specific price and bar/time value. However, this position is flexible, as a script can modify a label’s coordinates any number of times.

In the built-in [Zig Zag](https://www.tradingview.com/support/solutions/43000591664-zig-zag/) indicator, text labels display the calculated pivot prices and, depending on the selected inputs, can also display the reversal price and cumulative volume data within these same labels. The indicator takes advantage of several dynamic label features when building the concatenated label text and setting each label’s high/low position, color, and variable offset:

Many label.style_* options are available to customize a label’s visual appearance, including standard pointing labels and shape-based labels like crosses, triangles, arrows, or flags. The indicator above uses the [label.style_none](https://www.tradingview.com/pine-script-reference/v6/#const_label.style_none) style to display the text on the chart without a visible label shape or outline. See the table in the [positioning labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) section of the [Text and shapes](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) page for all available label styles.

## Labels (cont. 1)

The versatility of labels also makes them particularly useful for [debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) scripts. A label can easily show calculated numeric values, strings, or test conditions directly on the chart with little extra code. Scripts can even display empty labels without text to create quick visual markers, for example, to verify that conditions occur on their expected bars.

## Tables

[Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) are special drawing objects useful for displaying customized, organized information that isn’t connected to the chart’s price or bar scales.

Tables are anchored to the pane space itself, not to any x or y chart coordinates. As such, they remain fixed in size and position when zooming into or scrolling across the chart, even if they are overlayed in the main pane. Like other [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), tables do not change the data they display when the user hovers over different bars.

Scripts can draw tables in one of nine fixed pane positions, specified by the top, middle, or bottom vertical region of the pane and the corresponding left, center, or right horizontal region:

If a script displays more than one table in the same location, the table that is drawn latest in the code replaces any previous tables.

Similar to other drawings, tables have various features that scripts can modify during execution using setter functions. These include table-specific features like the frame, border, and height/width in the pane, as well as cell-specific features like background color, alignment, and [text formatting](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md).

A customization feature unique to tables is that, within the same table object, each cell can have different visual properties.

For example, the built-in [Performance](https://www.tradingview.com/support/solutions/43000736064-performance/) indicator shows the price percentage change at multiple timeframes for a group of symbols. It uses a variable color intensity for the cell background colors to represent each value’s absolute strength. The tabular format and dynamic cell colors make it easy to compare values across symbols and timeframes at a glance:
