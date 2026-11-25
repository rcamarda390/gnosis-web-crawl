---
title: "Maps: Shallow copies"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Shallow copies."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-12.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Shallow copies.

## Shallow copies

Scripts can make a shallow copy of an id map by using the [map.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.copy) function. Modifications to a shallow copy do not affect the original id map or its internal insertion order.

For example, this script constructs an m map with the keys “A”, “B”, “C”, and “D” assigned to four random values between 0 and 10. It then creates an mCopy map as a shallow copy of the m map and updates the values associated with its keys. The script displays the key-value pairs from the two maps on the chart using our custom debugLabel() method:

```
//@version=6
indicator("Shallow copy demo")

//@function Displays the key-value pairs of `this` map in a label.
method debugLabel(
     map<string, float> this, int barIndex = bar_index, color bgColor = color.blue,
     color textColor = color.white, string note = ""
 ) =>
    //@variable The text to display in the label.
    labelText = note + "\n{"
    for [key, value] in this
        labelText += str.format("{0}: {1}, ", key, value)
    labelText := str.replace(labelText, ", ", "}", this.size() - 1)

    if barstate.ishistory
        label result = label.new(
             barIndex, 0, labelText, color = bgColor, style = label.style_label_center,
             textcolor = textColor, size = size.huge
         )

if bar_index == last_bar_index - 1
    //@variable A map of `string` keys and pseudorandom `float` values.
    m = map.new<string, float>()

    // Assign pseudorandom values to an array of keys in `m`.
    for key in array.from("A", "B", "C", "D")
        m.put(key, math.random(0, 10))

    //@variable A shallow copy of `m`.
    mCopy = m.copy()

    // Assign the insertion order value `i` to each `key` in `mCopy`.
    for [i, key] in mCopy.keys()
        mCopy.put(key, i)

    // Display the labels.
    m.debugLabel(bar_index, note = "Original")
    mCopy.debugLabel(bar_index + 10, color.purple, note = "Copied and changed")
```

## Deep copies

While a [shallow copy](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) will suffice when copying maps that have values of a [fundamental type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), it’s crucial to understand that shallow copies of a map with elements of a reference type ([line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) or a [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)) point to the same objects as the original. Modifying the objects referenced by a shallow copy’s elements affect the objects referenced by the original map and vice versa.

To ensure changes to objects referenced by a copied map do not affect instances referenced in other locations, one can make a deep copy by creating a new map with key-value pairs containing copies of each value in the original map.

This example creates an original map to store [string](https://www.tradingview.com/pine-script-reference/v6/#type_string) key elements and [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) value elements, then [puts](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) a key-value pair into it. The script copies the map to a shallow variable via the built-in [map.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.copy) method, then to a deep variable using a custom deepCopy() method.
