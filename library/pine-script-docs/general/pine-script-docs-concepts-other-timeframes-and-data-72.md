---
title: "Other timeframes and data: ​request.footprint()​ (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.footprint()​ (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-71.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-73.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.footprint()​ (cont. 4).

## ​request.footprint()​ (cont. 4)

Note that:
- The id parameter of each footprint.*() function does not allow [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) arguments. Therefore, this script uses [ternary operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) that execute footprint.*() calls only if the retrieved [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) ID is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). If no data is available, the operations return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) directly without executing the calls.
- On timeframes higher than or equal to “1D”, a footprint’s total volume might differ significantly from the value of the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) variable. Such differences occur for some instruments because EOD data feeds can include data from block trades, OTC trades, and other sources, whereas requested intraday data feeds do not. See the [Data feeds](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section to learn more about the types of data feeds and their differences.

## ​request.footprint()​ (cont. 5)

While some of the footprint.*() functions retrieve values representing overall metrics for a requested volume footprint, as shown above, others retrieve the IDs of [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) objects that contain data for individual rows from the footprint for more detailed analysis. For instance, the [footprint.poc()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.poc) function retrieves the ID of the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) object that contains data for a footprint’s Point of Control row (i.e., the row with the highest total volume), and the [footprint.rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.rows) function constructs an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) containing the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) IDs for every row within a footprint.

Scripts can use non-na IDs of the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) type in calls to the built-in volume_row.*() functions to retrieve data for a specific footprint row, including the row’s price levels, volume sums, volume delta, and buy or sell imbalances.
