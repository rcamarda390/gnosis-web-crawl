---
title: "Release notes: September 2026"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: September 2026."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-4.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: September 2026.

## September 2026

#### Tables in the bottom panel

Users can now move [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) drawn by a script into a separate tab in the chart’s bottom panel. To move a script’s tables to the panel, open the “More” menu in the script’s status line and select the “Move tables to bottom” option. To move the tables back to the chart, select “Move tables to chart” from the “More” menu or from the context menu opened at the top of the panel’s tab.

Tables in the bottom panel have different positioning and cell-sizing rules from those on the chart. All tables stack vertically in order from first to last, regardless of the position and force_overlay arguments of each [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.new) call. The cells of each table also stretch as necessary to fit the allocated width and height within the pane, without truncating the displayed text. Additionally, users can select and copy the text from tables in the bottom panel, unlike tables displayed on the chart.

See the [Displaying tables in the bottom panel](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) section of the [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) page to learn more about this feature and how it works.

#### Improved line wrapping in square brackets

We’ve improved the [line wrapping](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) behaviors for code within square brackets ([ ]). Previously, all line-wrapped [history-referencing operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or [tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) required indenting each line after the first by any number of spaces that was not a multiple of four. The only exception was for square brackets enclosed in a set of parentheses, because code within parentheses can contain any amount of indentation, whether zero or a multiple of four spaces.

## September 2026 (cont. 1)

We’ve extended the indentation flexibility for code in parentheses to all code between square brackets. Now, wrapped code within square brackets can use any amount of indentation without restriction. For example:

```
//@version=6
indicator("Four-space indentation in square brackets demo")

// This function definition line wraps history-referencing operations and the tuple return using indentation
// in multiples of four spaces.
ohlcChange(int length) =>
    float oChange = open - open[
        length]                     // Indented by eight spaces.
    float hChange = high - high[
        length                      // Indented by eight spaces.
    ]                               // Indented by four spaces.
    float lChange = low - low[
            length                  // Indented by 12 spaces.
        ]                           // Indented by eight spaces.
    float cChange = close - close[
    length                          // Indented by four spaces.
            ]                       // Indented by 12 spaces.
    [
oChange, hChange,                   // No indentation.
                lChange, cChange    // Indented by 16 spaces.
    ]                               // Indented by four spaces.

// This tuple declaration lists all identifiers on separate lines, using multiples of four spaces for indentation.
// Previously, such a declaration caused a compilation error.
[
    oc,                             // Indented by four spaces.
        hc,                         // Indented by eight spaces.
            lc,                     // Indented by 12 spaces.
                cc                  // Indented by 16 spaces.
] = ohlcChange(10)                  // No indentation.

plotcandle(oc, hc, lc, cc, "Change candles")
```
