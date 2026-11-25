---
title: "Type system: Reference types (cont. 12)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Reference types (cont. 12)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-24.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Reference types (cont. 12).

## Reference types (cont. 12)

- The [footprint.rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.rows) function creates an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) that contains the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) IDs for every row within the volume footprint, sorted in ascending order by the rows’ price levels. The first element refers to the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) object for the lowest row, and the last refers to the one for the highest row. The array’s type identifier is array<volume_row>. See the [Collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section below to learn more about collection type identifiers.

NoteThe va_percent argument of a [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) call specifies the percentage of the total volume that the resulting [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object uses for the volume footprint’s Value Area. Therefore, changes to the argument directly affect the results of [footprint.vah()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.vah) and [footprint.val()](https://www.tradingview.com/pine-script-reference/v6/#fun_footprint.val) calls that use the returned ID.

## Reference types (cont. 13)

The only way to access objects of the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) type is by calling any of the above functions using a valid [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) ID. Scripts can retrieve data from objects of this type for detailed footprint analysis by using their IDs in calls to the functions in the volume_row namespace. Each function has an id parameter that requires a non-na ID of the [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) type:
- The [volume_row.up_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.up_price) function returns the upper price level of the footprint row.
- The [volume_row.down_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.down_price) function returns the lower price level of the footprint row.
- The [volume_row.buy_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.buy_volume) function calculates the total “buy” volume for the footprint row.
- The [volume_row.sell_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.sell_volume) function calculates the total “sell” volume for the footprint row.
- The [volume_row.total_volume()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.total_volume) function calculates the sum of the footprint row’s total “buy” volume and total “sell” volume.
- The [volume_row.delta()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.delta) function calculates the volume delta for the footprint row. The value represents the difference between the row’s “buy” volume and “sell” volume. A positive value indicates that the row’s “buy” volume exceeds its “sell” volume, and a negative value indicates the opposite.
