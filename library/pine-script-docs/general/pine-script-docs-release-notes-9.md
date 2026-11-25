---
title: "Release notes: April 2026 (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: April 2026 (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-10.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: April 2026 (cont. 4).

## April 2026 (cont. 4)

Refer to the [Sorting arrays of user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section of the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) page and the [Sorting matrices of user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) section of the [Matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) page to learn more about sorting UDT collections and the sort_field parameter.

## January 2026

#### Footprint requests

We’ve added a new [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function and two new data types, [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) and [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row). These features enable scripts to retrieve and work with [volume footprint](https://www.tradingview.com/support/solutions/43000726164-volume-footprint-charts-a-complete-guide/) data for a chart’s dataset:
- The [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function requests volume footprint information for the current bar. It returns either the reference (ID) of a [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if no footprint data is available for the bar.
- A [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object contains the available volume footprint data retrieved for a specific bar. Scripts can use IDs of this type with the new footprint.*() functions to retrieve a bar’s overall footprint information, such as its total “buy” or “sell” volume and overall volume delta, or to retrieve [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) IDs for individual rows within the footprint, including those for the bar’s Point of Control (POC) and Value Area (VA) boundaries.
- A [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) object contains data for a specific footprint row. Scripts can use IDs of this type with the new volume_row.*() functions to retrieve a footprint row’s information, including its price levels, volume values, volume delta, and imbalances.

## January 2026 (cont. 1)

Programmers who have a Premium or Ultimate [plan](https://www.tradingview.com/pricing/) can use these features to create scripts that analyze volume footprint information across bars or perform custom footprint-based calculations. For example:
