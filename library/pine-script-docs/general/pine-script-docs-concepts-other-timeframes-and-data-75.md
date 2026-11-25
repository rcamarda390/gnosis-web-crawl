---
title: "Other timeframes and data: ​request.footprint()​ (cont. 8)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.footprint()​ (cont. 8)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-74.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-76.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.footprint()​ (cont. 8).

## ​request.footprint()​ (cont. 8)

Note that:
- As with the built-in functions for most other [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), scripts can call footprint.*() and volume_row.*() built-ins as functions or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md). This script calls the built-ins using method syntax.
- The array created by [footprint.rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.rows) sorts its elements in ascending order by price level, where the first element refers to the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) object for the row with the lowest prices, and the last refers to the one for the row with the highest prices.
- The results of [volume_row.has_buy_imbalance()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.has_buy_imbalance) and [volume_row.has_sell_imbalance()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.has_sell_imbalance) calls depend on the imbalance_percent argument of the [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) call that creates the parent [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object. In this example, the “Imbalance percentage” input controls the argument, and therefore controls the behavior of the script’s volume_row.has_*_imbalance() calls.

To learn more about the [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) and [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) types, and the available functions in their namespaces, refer to the [footprint and volume_row](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page.

## ​request.footprint()​ (cont. 9)

For more information about volume footprints and how they work, refer to the [Volume footprint charts](https://www.tradingview.com/support/solutions/43000726164-volume-footprint-charts-a-complete-guide/) article in our Help Center.

## Requesting footprints on other datasets

Scripts can request volume footprint data, or the results of calculations that use footprint data, from other datasets by passing an expression that returns or uses IDs of the [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) or [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) type as the expression argument in a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) or [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function call. If a call to either of these functions requests the result of an expression that relies on volume footprint data, it calculates footprints on the specified dataset rather than the script’s main dataset.

For example, the following script requests volume footprint data for the last confirmed period on a specified higher timeframe, then uses the data to display [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) across the current period for footprint rows whose total volume equals or exceeds an input percentage of the Point of Control (POC) row’s total volume.
