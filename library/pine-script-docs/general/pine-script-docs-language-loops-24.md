---
title: "Loops: Looping through maps (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Looping through maps (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-25.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Looping through maps (cont. 2).

## Looping through maps (cont. 2)

Let’s consider a simple example demonstrating how a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop works on a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map). When the script below executes on the last historical bar, it declares a simpleMap variable to reference a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) of “string” keys and “float” values. The script uses [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put) to insert the keys from the newKeys array into the collection with corresponding values from [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) calls. Then, it uses a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to iterate through the key-value pairs from the map and construct the displayText string. After the loop ends, the script uses a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) to visualize the string:

## Looping through maps (cont. 3)

```
//@version=6
indicator("Looping through map demo")

if barstate.islastconfirmedhistory
    //@variable A map of "string" keys and "float" values to render within a `label`.
    map<string, float> simpleMap = map.new<string, float>()

    //@variable An array of "string" values representing the keys to put into the map.
    array<string> newKeys = array.from("A", "B", "C", "D", "E")
    // Put key-value pairs into the `simpleMap`.
    for key in newKeys
        simpleMap.put(key, math.random(1, 20))

    //@variable A "string" representation of the `simpleMap` contents. Modified within a loop.
    string displayText = "simpleMap content: \n "

    // Loop through each key-value pair within the `simpleMap`.
    for [key, value] in simpleMap
        // Add a "string" representation of the pair to the `displayText`.
        displayText += key + ": " + str.tostring(value, "#.##") + "\n "

    // Draw a `label` showing the `displayText` on the current bar.
    label.new(
         x = bar_index, y = 0, text = displayText, color = color.green, textcolor = color.white,
         size = size.huge, textalign = text.align_left, style = label.style_label_center
     )
```

Note that:
- This script uses [both forms](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop statement. The first loop iterates through the “string” elements of the newKeys array to put key-value pairs into the map referenced by simpleMap, and the second iterates directly through the map’s key-value pairs to construct the custom string.

Notice

## Looping through maps (cont. 4)

In contrast to [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) cannot change in size while a script iterates through them directly using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop. Attempting to add or remove a map’s key-value pairs while looping through it with this structure typically causes a runtime error.

To correctly modify a map’s size within a loop, programmers can do any of the following:
- Make a [copy](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) of the map and loop through that copied instance.
- Use a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to iterate through the [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys) array.
- Use a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) or [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop instead of a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop.

[

Previous

#### Conditional structures](/pine-script-docs/language/conditional-structures)[

Next

#### Built-ins](/pine-script-docs/language/built-ins)
