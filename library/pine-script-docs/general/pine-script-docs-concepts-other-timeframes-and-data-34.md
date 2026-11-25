---
title: "Other timeframes and data: Requesting collections (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requesting collections (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-33.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-35.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requesting collections (cont. 1).

## Requesting collections (cont. 1)

With our Wrapper UDT defined, we can now pass the IDs of [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of the UDT to the expression parameter in [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf).

A straightforward approach is to use a call to the type’s built-in *.new() function as the expression argument. For example, this line of code uses a call to Wrapper.new() with array.from(close) as the collection argument directly within the [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) call:

```
//@variable An array of `Wrapper` IDs requested from the 1-minute timeframe.
array<Wrapper> wrappers = request.security_lower_tf(syminfo.tickerid, "1", Wrapper.new(array.from(close)))
```

Alternatively, we can create a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) that returns a reference to an [object](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of the [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and call that function within [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf). For instance, this code calls a custom newWrapper() function that returns a Wrapper ID as the expression argument:

```
//@function Creates a new `Wrapper` instance to wrap the specified `collection`.
newWrapper(array<float> collection) =>
    Wrapper.new(collection)

//@variable An array of `Wrapper` IDs requested from the 1-minute timeframe.
array<Wrapper> wrappers = request.security_lower_tf(syminfo.tickerid, "1", newWrapper(array.from(close)))
```

## Requesting collections (cont. 2)

The result with either of the above is an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing Wrapper IDs from all available intrabars in the chart bar, which the script can use to reference Wrapper instances from specific intrabars and use their collection fields in additional operations.

The script below utilizes this approach to collect the IDs of [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) containing intrabar data from a lowerTimeframe, then uses those arrays to display data from a specific lower-timeframe bar. Its custom Prices type contains a single data field to reference array<float> instances that hold price data, and the user-defined newPrices() function returns the ID of a Prices object.

The script calls [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) with a newPrices() call as its expression argument to retrieve the ID of an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing Prices IDs from each intrabar in the chart bar, then uses [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) to get the ID from a specified available intrabar, if it exists. Lastly, it uses [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) on the data array referenced by that instance and calls [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) to display its values on the chart:
