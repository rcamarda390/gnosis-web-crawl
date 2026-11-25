---
title: "Type system: Reference types (cont. 10)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Reference types (cont. 10)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-23.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Reference types (cont. 10).

## Reference types (cont. 10)

Some of the available footprint.*() functions return values representing overall metrics from a specific bar’s volume footprint:
- The [footprint.buy_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.buy_volume) function calculates the total “buy” volume for the volume footprint.
- The [footprint.sell_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.sell_volume) function calculates the total “sell” volume for the volume footprint.
- The [footprint.total_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.total_volume) function calculates the sum of the footprint’s total “buy” volume and total “sell” volume.
- The [footprint.delta()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.delta) function calculates the volume footprint’s overall volume delta. The value represents the difference between the footprint’s total “buy” volume and total “sell” volume. A positive value indicates that the total “buy” volume is greater than the total “sell” volume, and a negative value indicates the opposite.

## Reference types (cont. 11)

The other footprint.*() functions retrieve the IDs of [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) objects that contain data for individual rows in the volume footprint represented by a [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object:
- The [footprint.poc()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.poc) function finds the Point of Control (POC) row of the volume footprint and returns the ID of a [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) object containing data for that row. The POC is the footprint row that has the largest total volume.
- The [footprint.vah()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.vah) function finds the Value Area High (VAH) row of the volume footprint and returns a [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) ID for that row. The VAH row is the highest one in the footprint’s Value Area.
- The [footprint.val()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.val) function finds the Value Area Low (VAL) row of the volume footprint and returns a [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) ID for that row. The VAL row is the lowest one in the footprint’s Value Area.
- The [footprint.get_row_by_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.get_row_by_price) function searches the volume footprint to find the row whose price range includes a specified price level. If the price belongs to one of the footprint’s rows, the function returns the ID of the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) object that contains the data for that row. If the price level does not belong to any row in the footprint, the function returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
