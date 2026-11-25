---
title: "Limitations: Intrabars"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/limitations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Limitations: Intrabars."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-8.md
---

# Limitations

> Source: https://www.tradingview.com/pine-script-docs/writing/limitations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Limitations: Intrabars.

## Intrabars

Scripts can retrieve up to the most recent 200,000 intrabars (lower-timeframe bars) via the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) or [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) functions, depending on the user’s plan:
- All non-professional plans – Basic, Essential, Plus, and Premium – can request up to 100K bars of data.
- Expert plans have access to 125K bars of data.
- Ultimate plans can request 200K lower-timeframe bars.

The calc_bars_count parameter of the request.*() functions limits the intrabar data retrieved by a request. If a request.*() call does not include a calc_bars_count argument, the number of requested bars is the same as the number of [chart bars](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) available for the symbol and timeframe. Otherwise, the function retrieves up to the specified number of bars, depending on the span of the dataset. The largest possible number of bars in the request depends on the limits listed above.

The number of bars on the chart’s timeframe covered by a lower-timeframe request varies with the number of intrabars available for each chart bar. For example, if a script running on a 60-minute chart uses a request.*() call that requests data from the 1-minute timeframe, that call can retrieve data for up to 60 intrabars per chart bar. If the call uses the argument calc_bars_count = 100000, the minimum number of chart bars covered by the request is 1666, because 100000 / 60 = 1666.67. However, it’s important to note that a that a provider might not report data for every minute within an hour. Therefore, such a request might cover more chart bars, depending on the available data.

## Tuple element limit

All the request.*() function calls in a script taken together cannot return more than 127 tuple elements. When the combined tuple size of all request.*() calls will exceed 127 elements, one can instead utilize [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to request a greater number of values.

The example below outlines this limitation and the way to work around it. The first [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call represents using a tuple with 128 elements as the expression argument. Since the number of elements is greater than 127, it would result in an error.

To avoid the error, we can use those same values as fields within an [object](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of a [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and pass its ID to the expression instead:

```
//@version=6
indicator("Tuple element limit")

s1 = close
s2 = close * 2
...
s128 = close * 128

// Causes an error.
[v1, v2, v3, ..., v128] = request.security(syminfo.tickerid, "1D", [s1, s2, s3, ..., s128])

// Works fine:
type myType
    float v1
    float v2
    float v3
    ...
    float v128

myObj = request.security(syminfo.tickerid, "1D", myType.new(s1, s2, s3, ..., s128))
```

Note that:
- This example outlines a scenario where the script tries to evaluate 128 tuple elements in a single [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call. The same limitation applies if we were to split the tuple request across multiple calls. For example, two [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls that each retrieve a tuple with 64 elements will also cause an error.
