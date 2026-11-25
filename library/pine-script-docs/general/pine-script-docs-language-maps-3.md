---
title: "Maps: Putting and getting key-value pairs"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Putting and getting key-value pairs."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-4.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Putting and getting key-value pairs.

## Putting and getting key-value pairs

The [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put) function is one that map users will utilize quite often, as it's the primary method to put a new key-value pair into a map. It associates the key argument with the value argument in the call and adds the pair to the id map.

If the key argument in the [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put) call already exists in the map's [keys](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys), the new pair passed into the function will replace the existing one.

To retrieve the value from a map id associated with a given key, use [map.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.get). This function returns the value if the id map [contains](https://www.tradingview.com/pine-script-reference/v6/#fun_map.contains) the key. Otherwise, it returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

The following example calculates the difference between the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) values from when [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) was last rising and falling over a given length with the help of [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put) and [map.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.get) methods. The script puts a ("Rising", bar_index) pair into the data map when the price is rising and puts a ("Falling", bar_index) pair into the map when the price is falling. It then puts a pair containing the “Difference” between the “Rising” and “Falling” values into the map and plots that pair’s value on the chart:

## Putting and getting key-value pairs (cont. 1)

```
//@version=6
indicator("Putting and getting demo")

//@variable The length of the `ta.rising()` and `ta.falling()` calculation.
int length = input.int(2, "Length")

//@variable A map associating `string` keys with `int` values.
var data = map.new<string, int>()

// Put a new ("Rising", `bar_index`) pair into the `data` map when `close` is rising.
if ta.rising(close, length)
    data.put("Rising", bar_index)
// Put a new ("Falling", `bar_index`) pair into the `data` map when `close` is falling.
if ta.falling(close, length)
    data.put("Falling", bar_index)

// Put the "Difference" between current "Rising" and "Falling" values into the `data` map.
data.put("Difference", data.get("Rising") - data.get("Falling"))

//@variable The difference between the last "Rising" and "Falling" `bar_index`.
int index = data.get("Difference")

//@variable Returns `color.green` when `index` is positive, `color.red` when negative, and `color.gray` otherwise.
color indexColor = index > 0 ? color.green : index < 0 ? color.red : color.gray

plot(index, color = indexColor, style = plot.style_columns)
```

Note that:
- This script replaces the values associated with the “Rising”, “Falling”, and “Difference” keys on successive [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put) method calls, as each of these keys is unique and can only appear once in the data map.
- Replacing the pairs in a map does not change the internal insertion order of its keys. We discuss this further in the [next section](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md).
