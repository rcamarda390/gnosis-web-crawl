---
title: "Other timeframes and data: ​request.footprint()​ (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.footprint()​ (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-72.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-74.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.footprint()​ (cont. 6).

## ​request.footprint()​ (cont. 6)

The advanced example below retrieves and displays detailed volume footprint information for visible chart bars. On each visible bar, the script requests a [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) ID using [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint). If the ID is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the script calls [footprint.rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.rows) to create an array containing the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) IDs for all rows in the footprint, and uses other footprint.*() calls to retrieve the individual IDs for the footprint’s POC and Value Area rows.

Afterward, the script loops through the array using a [for...in loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md). It calls multiple volume_row.*() functions within the loop to retrieve price levels, categorized volume values, volume delta, and imbalance states for each row. On each iteration, the script formats the retrieved “buy” and “sell” volume, volume delta, and imbalance information for the current row into a string, and then displays the text in a box drawn at the row’s price range in a separate pane. Each box uses a gradient background color based on the row’s volume delta and its total volume relative to the POC row’s total volume. The text color of each box is the chart’s foreground color if the row is the POC, purple if the row is a VA boundary, and gray otherwise.

The script also plots the retrieved POC levels and the VA boundaries as circles on the main chart pane for visual reference:
