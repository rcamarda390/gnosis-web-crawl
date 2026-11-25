---
title: "Other timeframes and data: Requestable data (cont. 18)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requestable data (cont. 18)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-28.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requestable data (cont. 18).

## Requestable data (cont. 18)

```
//@version=6
indicator("Requesting collections demo", "Bar range ratio")

//@variable The ticker ID to request data from.
string symbol = input.symbol("", "Symbol")
//@variable The timeframe of the request.
string timeframe = input.timeframe("30", "Timeframe")

//@variable A map with "string" keys and "float" values.
var map<string, float> data = map.new<string, float>()

// Put key-value pairs into the `data` map.
map.put(data, "High", high)
map.put(data, "Low", low)
map.put(data, "Highest", ta.highest(10))
map.put(data, "Lowest", ta.lowest(10))

//@variable A new `map` whose data is calculated from the last confirmed bar of the requested context.
map<string, float> otherData = request.security(symbol, timeframe, data[1], lookahead = barmerge.lookahead_on)

//@variable The ratio of the context's bar range to the max range over 10 bars. Returns `na` if no data is available.
float ratio = na
if not na(otherData)
    ratio := (otherData.get("High") - otherData.get("Low")) / (otherData.get("Highest") - otherData.get("Lowest"))

//@variable A gradient color for the plot of the `ratio`.
color ratioColor = color.from_gradient(ratio, 0, 1, color.purple, color.orange)

// Plot the `ratio`.
plot(ratio, "Range Ratio", ratioColor, 3, plot.style_area)
```

## Requestable data (cont. 19)

Note that:
- The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call in this script can return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if no data is available from the specified context. Since one cannot call [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) on a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) variable when its value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), we’ve added an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure to only calculate a new ratio value when otherData references a valid [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) instance.

#### User-defined types

[User-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) are composite types containing an arbitrary number of fields, which can be of any available type, including other [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can retrieve the IDs of [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) produced by [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) from other contexts if their fields consist of:
- Fundamental types
- [Chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)
- [Collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that satisfy the criteria listed in the [section above](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- Other [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) whose fields consist of any of these types

The following example requests an [object](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) ID using a specified symbol and displays its field values on a chart pane.
