---
title: "Type system: Reference types (cont. 14)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Reference types (cont. 14)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-25.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Reference types (cont. 14).

## Reference types (cont. 14)

- The [volume_row.has_buy_imbalance()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.has_buy_imbalance) function checks whether the footprint row has a buy imbalance, based on the imbalance_percent argument of the original [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) call. It returns true if the row’s “buy” volume exceeds the “sell” volume of the row below it by the specified percentage, and false otherwise.
- The [volume_row.has_sell_imbalance()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.has_sell_imbalance) function checks whether the footprint row has a sell imbalance, based on the imbalance_percent argument of the original [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) call. It returns true if the row’s “sell” volume exceeds the “buy” volume of the row above it by the specified percentage, and false otherwise.

NoteThe imbalance_percent argument of a [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) call determines the percentage difference that the resulting footprint uses for detecting volume imbalances. Changing the argument directly affects the results of the [volume_row.has_buy_imbalance()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.has_buy_imbalance) and [volume_row.has_sell_imbalance()](https://www.tradingview.com/pine-script-reference/v6/#fun_volume_row.has_sell_imbalance) calls that use [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) IDs from the [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object created by the request.

## Reference types (cont. 15)

See the [request.footprint()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page for more information about footprint requests, and for examples that demonstrate how to use the footprint.*() and volume_row.*() functions to retrieve footprint data.

To learn more about volume footprints and how they work, refer to the [Volume footprint charts](https://www.tradingview.com/support/solutions/43000726164-volume-footprint-charts-a-complete-guide/) article in our Help Center.

#### Collections

Pine Script collections ([arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md)) are objects that store values or the IDs (references) of other objects as elements. Collection types enable scripts to group multiple values or IDs in a single location and perform advanced calculations. Arrays and matrices contain elements of one specific type. Maps can contain data of two types: one type for the keys, and another for the corresponding value elements. The array, matrix, and map namespaces include all the built-in functions for creating and managing collections.

A collection’s type identifier consists of two parts: a keyword defining the collection’s category ([array](https://www.tradingview.com/pine-script-reference/v6/#type_array), [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix), or [map](https://www.tradingview.com/pine-script-reference/v6/#type_map)), and a type template specifying the types of elements that the collection stores. The type template for array or matrix types consists of a single type keyword enclosed in angle brackets (e.g., <int> for a collection of “int” values). The type template for a map type consists of two comma-separated keywords surrounded by angle brackets (e.g., <string, int> for a map of “string” keys and “int” values).
