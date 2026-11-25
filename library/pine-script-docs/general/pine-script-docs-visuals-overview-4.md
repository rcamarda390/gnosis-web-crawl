---
title: "Overview: Display in other locations (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Display in other locations (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-5.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Display in other locations (cont. 2).

## Display in other locations (cont. 2)

The format and precision parameters of plot*() functions can further customize how numeric results appear in the status line, price scale, and Data Window. The format parameter specifies whether to format plot values as prices, percentages, or volume. The precision parameter specifies the number of decimal digits that plot values include for non-volume formats. See the [plot() parameters](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) section of the [Plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) page to learn more.

Additionally, users can manage whether numeric plot results are visible for a given indicator or chart by using settings at both the indicator and chart level, without editing any source code (see the Help Center article on how to [hide values of indicators](https://www.tradingview.com/support/solutions/43000659666-i-want-to-hide-the-values-of-individual-indicators/) for more). An indicator’s settings control whether any plot values appear in that indicator’s status line and price scale. A chart’s settings control whether status line and price scale values appear at all in any indicators on that chart. Disabling the indicator settings overrides the script’s per-plot display properties, while the chart settings override both.

Users can also customize the visibility, color, and style of plot visuals without needing to create new inputs or edit the script. Settings are automatically generated in the indicator’s “Style” tab for every plot visual in the script, regardless of their display state:

Note that if the script generates any dynamic colors, the color pickers in the “Style” settings do not display. See the [Maintaining automatic color selectors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) section of the [Colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) page to learn more.

## Display in other locations (cont. 3)

The display.* arguments represent the default state of the script’s plot visuals. Disabling a plot from the indicator’s “Style” settings and then reactivating it causes the plot to revert to [display.all](https://www.tradingview.com/pine-script-reference/v6/#const_display.all), unless the indicator is reset to its default settings.

TipTo prevent users from changing a plot’s properties from the script’s “Settings/Style” tab, set the plot*() call’s editable argument to false.

The ability to display outputs in several locations and to visually track a series across the chart bars makes plot visuals useful debugging tools. See the [Plots and chart colors](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page for more information.
