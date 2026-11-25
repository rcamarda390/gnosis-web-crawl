---
title: "Maps: Inspecting keys and values (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Inspecting keys and values (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-7.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Inspecting keys and values (cont. 2).

## Inspecting keys and values (cont. 2)

Below, we've added a line of code that calls [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put) as a method to insert a new value with the “Second” key into the m map, overwriting the previous value associated with that key. Although the script puts this new key-value pair into the map after the inserting one with the “Third” key, the pair's key and value are still second in the keys and values arrays, because the key is already present in the map before the new call:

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

    // Overwrite the "Second" pair in `m`. This will NOT affect the insertion order.
    // The key and value will still appear second in the `keys` and `values` arrays.
    m.put("Second", -2)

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

## Inspecting keys and values (cont. 3)

NoticeThe elements in a [map.values()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.values) array store the same values or references as the id map. If a map’s value elements are of any reference type, including [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), or a [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), modifying the instances referenced by the [map.values()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.values) array also affects those referenced by the original id map, because the contents of both collections point to identical objects.

#### ​map.contains()​

To check if a specific key exists within an id map, use [map.contains()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.contains). This function is a convenient alternative to calling [array.includes()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.includes) on the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) returned from [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys).

For example, this script checks if various keys exist within an m map, then displays the results in a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label):
