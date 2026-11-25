---
title: "Maps: Scope and history (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Scope and history (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-14.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Scope and history (cont. 1).

## Scope and history (cont. 1)

```
//@version=6
indicator("Scope and history demo", overlay = true)

//@variable The source value for EMA calculation.
float source = input.source(close, "Source")

//@variable A map containing global key-value pairs.
globalData = map.new<int, float>()

//@function Calculates a set of EMAs and updates the key-value pairs in `globalData`.
update() =>
    //@variable The previous map instance assigned to `globalData`.
    map<int, float> previous = globalData[1]

    // Put key-value pairs with keys 10-200 into `globalData` if `previous` is `na`.
    if na(previous)
        for i = 10 to 200
            globalData.put(i, source)
    else
        // Iterate each `key` and `value` in the `previous` map.
        for [key, value] in previous
            //@variable The smoothing parameter for the `key`-length EMA.
            float alpha = 2.0 / (key + 1.0)
            //@variable The `key`-length EMA value.
            float ema = (1.0 - alpha) * value + alpha * source
            // Put the `key`-length `ema` into the `globalData` map.
            globalData.put(key, ema)

// Update the `globalData` map.
update()

//@variable The array of values from `globalData` in their insertion order.
array<float> values = globalData.values()

// Plot the max EMA, min EMA, and 50-bar EMA values.
plot(values.max(), "Max EMA", color.green, 2)
plot(values.min(), "Min EMA", color.red, 2)
plot(globalData.get(50), "50-bar EMA", color.orange, 3)
```

## Maps of other collections

Maps cannot directly store references to other maps, [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), or [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) as value elements, but they can hold references to objects of a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) whose fields can reference other collections.

For example, suppose we want to create a “2D” map that uses [string](https://www.tradingview.com/pine-script-reference/v6/#type_string) keys to access nested maps that hold pairs of [string](https://www.tradingview.com/pine-script-reference/v6/#type_string) keys and [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) values. Since maps cannot directly reference other collections, we will first create a wrapper type with a field to reference a map<string, float> instance, like so:

```
//@type A wrapper type for maps with `string` keys and `float` values.
type Wrapper
    map<string, float> data
```

With our Wrapper type defined, we can create maps containing [string](https://www.tradingview.com/pine-script-reference/v6/#type_string) keys and Wrapper references as values, where the data field of each object referenced by the map points to a map<string, float> instance:

```
mapOfMaps = map.new<string, Wrapper>()
```

The script below uses this concept to construct a map to reference other maps that hold OHLCV data requested from multiple tickers. The user-defined requestData() function requests price and volume data from a ticker, creates a <string, float> map, [puts](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) the data into it, then returns a Wrapper instance containing the new map.

## Maps of other collections (cont. 1)

The script puts the results from each call to requestData() into the map referenced by the mapOfMaps variable, creates a string representation of the nested maps with a user-defined toString() method, then displays the string on the chart using a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label):
