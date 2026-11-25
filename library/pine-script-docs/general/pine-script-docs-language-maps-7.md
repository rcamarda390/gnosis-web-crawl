---
title: "Maps: Inspecting keys and values (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Inspecting keys and values (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-8.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Inspecting keys and values (cont. 4).

## Inspecting keys and values (cont. 4)

```
//@version=6
indicator("Inspecting keys demo")

//@variable A map containing `string` keys and `string` values.
m = map.new<string, string>()

// Put key-value pairs into the map.
m.put("A", "B")
m.put("C", "D")
m.put("E", "F")

//@variable An array of keys to check for in `m`.
array<string> testKeys = array.from("A", "B", "C", "D", "E", "F")

//@variable An array containing all elements from `testKeys` found in the keys of `m`.
array<string> mappedKeys = array.new<string>()

for key in testKeys
    // Add the `key` to `mappedKeys` if `m` contains it.
    if m.contains(key)
        mappedKeys.push(key)

//@variable A string representing the `testKeys` array and the elements found within the keys of `m`.
string testText = str.format("Tested keys: {0}\nKeys found: {1}", testKeys, mappedKeys)

if bar_index == last_bar_index - 1
    //@variable Displays the `testText` in a label at the `bar_index` before the last.
    label debugLabel = label.new(
         bar_index, 0, testText, style = label.style_label_center,
         textcolor = color.white, size = size.huge
     )
```

## Removing key-value pairs

To remove a specific key-value pair from an id map, use [map.remove()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.remove). This function removes the key and its associated value from the map while preserving the insertion order of other key-value pairs. It returns the removed value if the map [contained](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) the specified key. Otherwise, it returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

To remove all key-value pairs from an id map at once, use [map.clear()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.clear).

The following script creates a new m map, [puts](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) key-value pairs into the map, uses a [map.remove()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.remove) method call within a loop to remove each valid key listed in the removeKeys array, then calls [map.clear()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.clear) as a method to remove all remaining key-value pairs. The script uses a custom debugLabel() method to display the [map.size()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.size), [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys), and [map.values()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.values) results for the map after each change:
