---
title: "Loops: Looping through maps"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Looping through maps."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-24.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Looping through maps.

## Looping through maps

The [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop statement is the primary, most convenient approach for iterating over the data within Pine Script [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md).

Unlike [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), maps are unordered collections that store data in key-value pairs. Rather than traversing an internal lookup index, a script references the keys from the pairs within a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) to access its values. Therefore, when looping through a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map), scripts must perform pair-wise iteration, which entails retrieving key-value pairs across iterations rather than indexed [elements](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) or [rows](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md).

Note that:
- Although [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) are unordered collections, Pine Script internally tracks the insertion order of their key-value pairs.

One way to access the data from a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) is to use the [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys) function, which returns an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing all the keys from the map, sorted in their insertion order. A script can use the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) structure to [loop through the array](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) of keys and call [map.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.get) to retrieve corresponding values:

```
for key in myMap.keys()
    value = myMap.get(key)
```

## Looping through maps (cont. 1)

However, the more convenient, recommended approach is to loop through a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) directly without creating new [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md). To loop through a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) directly, use the [second form](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop statement. Using this loop with a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) creates a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) containing a key and respective value on each iteration. As when looping through a [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys) array, this direct [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop iterates through a map’s contents in their insertion order:

```
for [key, value] in myMap
```

Note that:
- The second form of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop is the only way to iterate directly through a map. A script cannot directly loop through this collection type without retrieving a key and value on each iteration.
