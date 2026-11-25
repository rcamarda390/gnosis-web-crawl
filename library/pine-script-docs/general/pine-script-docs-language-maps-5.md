---
title: "Maps: Inspecting keys and values"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Inspecting keys and values."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-6.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Inspecting keys and values.

## Inspecting keys and values

#### ​map.keys()​ and ​map.values()​

To retrieve all keys and values put into a map, use [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys) and [map.values()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.values). These functions copy all keys/values within an id map to a new [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) object. Modifying the array returned from either of these functions does not affect the id map.

Although maps are unordered collections, Pine Script internally maintains the insertion order of a map's key-value pairs. As a result, the [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys) and [map.values()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.values) functions always return [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) with their elements ordered based on the id map's insertion order.

The script below demonstrates this by displaying the key and value arrays from an m map in a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) once every 50 bars. As we see on the chart, the order of elements in each array returned by m.keys() and m.values() aligns with the insertion order of the key-value pairs in m:

## Inspecting keys and values (cont. 1)

```
//@version=6
indicator("Keys and values demo")

if bar_index % 50 == 0
    //@variable A map containing pairs of `string` keys and `float` values.
    m = map.new<string, float>()

    // Put pairs into `m`. The map will maintain this insertion order.
    m.put("First", math.round(math.random(0, 100)))
    m.put("Second", m.get("First") + 1)
    m.put("Third", m.get("Second") + 1)

    //@variable An array containing the keys of `m` in their insertion order.
    array<string> keys = m.keys()
    //@variable An array containing the values of `m` in their insertion order.
    array<float> values = m.values()

    //@variable A label displaying the `size` of `m` and the `keys` and `values` arrays.
    label debugLabel = label.new(
         bar_index, 0,
         str.format("Pairs: {0}\nKeys: {1}\nValues: {2}", m.size(), keys, values),
         color = color.navy, style = label.style_label_center,
         textcolor = color.white, size = size.huge
     )
```

Note that:
- The value with the “First” key is a random whole number between 0 and 100. The “Second” value is one greater than the “First”, and the “Third” value is one greater than the “Second”.

It's important to note a map's internal insertion order does not change when replacing its key-value pairs. The locations of the new elements in the [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys) and [map.values()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.values) arrays will be the same as the old elements in such cases. The only exception is if the script completely [removes](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) the key beforehand.
