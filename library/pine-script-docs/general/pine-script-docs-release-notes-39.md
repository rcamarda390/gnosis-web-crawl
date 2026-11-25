---
title: "Release notes: June 2021"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: June 2021."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-38.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-40.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: June 2021.

## June 2021

New variable was added:
- barstate.islastconfirmedhistory - returns true if script is executing on the dataset's last bar when market is closed, or script is executing on the bar immediately preceding the real-time bar, if market is open. Returns false otherwise.

New function was added:
- round_to_mintick(x) - returns the value rounded to the symbol's mintick, i.e. the nearest value that can be divided by syminfo.mintick, without the remainder, with ties rounding up.

Expanded tostring() functionality. The function now accepts three new formatting arguments:
- format.mintick to format to tick precision.
- format.volume to abbreviate large values.
- format.percent to format percentages.

## May 2021

Improved backtesting functionality by adding the Leverage mechanism.

Added support for table drawings and functions for working with them. Tables are unique objects that are not anchored to specific bars; they float in a script’s space, independently of the chart bars being viewed or the zoom factor used. For more information, see the [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) User Manual page.

New functions were added:
- color.rgb(red, green, blue, transp) - creates a new color with transparency using the RGB color model.
- color.from_gradient(value, bottom_value, top_value, bottom_color, top_color) - returns color calculated from the linear gradient between bottom_color to top_color.
- color.r(color), color.g(color), color.b(color), color.t(color) - retrieves the value of one of the color components.
- array.from() - takes a variable number of arguments with one of the types: int, float, bool, string, label, line, color, box, table and returns an array of the corresponding type.

A new box drawing has been added to Pine Script, making it possible to draw rectangles on charts using the Pine Script syntax. For more details, see the Pine Script reference entry for [box.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.new) and the [Lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) User Manual page.

The color.new function can now accept series and input arguments, in which case, the colors will be calculated at runtime. For more information about this, see our [Colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) User Manual page.
