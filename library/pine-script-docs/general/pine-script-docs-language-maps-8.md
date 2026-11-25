---
title: "Maps: Removing key-value pairs (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Removing key-value pairs (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-9.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Removing key-value pairs (cont. 1).

## Removing key-value pairs (cont. 1)

```
//@version=6
indicator("Removing key-value pairs demo")

//@function Returns a label to display the keys and values from a map.
method debugLabel(
     map<string, int> this, int barIndex = bar_index,
     color bgColor = color.blue, string note = ""
 ) =>
    //@variable A string representing the size, keys, and values in `this` map.
    string repr = str.format(
         "{0}\nSize: {1}\nKeys: {2}\nValues: {3}",
         note, this.size(), str.tostring(this.keys()), str.tostring(this.values())
     )
    label.new(
         barIndex, 0, repr, color = bgColor, style = label.style_label_center,
         textcolor = color.white, size = size.huge
     )

if bar_index == last_bar_index - 1
    //@variable A map containing `string` keys and `int` values.
    m = map.new<string, int>()

    // Put key-value pairs into `m`.
    for [i, key] in array.from("A", "B", "C", "D", "E")
        m.put(key, i)
    m.debugLabel(bar_index, color.green, "Added pairs")

    //@variable An array of keys to remove from `m`.
    array<string> removeKeys = array.from("B", "B", "D", "F", "a")

    // Remove each `key` in `removeKeys` from `m`.
    for key in removeKeys
        m.remove(key)
    m.debugLabel(bar_index + 10, color.red, "Removed pairs")

    // Remove all remaining keys from `m`.
    m.clear()
    m.debugLabel(bar_index + 20, color.purple, "Cleared the map")
```

Note that:
- Not all strings in the removeKeys array are present in the keys of the map. Attempting to remove non-existent keys (“F”, “a”, and the second “B” in this example) has no effect on a map's contents.

## Combining maps

Scripts can combine two maps via [map.put_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put_all). This function puts all key-value pairs from the id2 map, in their insertion order, into the id1 map. As with [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put), if any keys in id2 are also present in id1, this function replaces the key-value pairs that contain those keys without affecting their initial insertion order.

This example contains a user-defined hexMap() function that maps decimal [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) keys to [string](https://www.tradingview.com/pine-script-reference/v6/#type_string) representations of their [hexadecimal](https://en.wikipedia.org//wiki/Hexadecimal) forms. The script uses this function to create two maps, mapA and mapB, then calls [map.put_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put_all) as a method to put all key-value pairs from mapB into mapA.

The script uses a custom debugLabel() function to display labels showing the [keys](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys) and [values](https://www.tradingview.com/pine-script-reference/v6/#fun_map.values) of mapA and mapB, then another label displaying the contents of mapA after putting all key-value pairs from mapB into it:
