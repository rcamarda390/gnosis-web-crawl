---
title: "Type system: Tuples (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Tuples (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-33.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-35.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Tuples (cont. 1).

## Tuples (cont. 1)

If a script’s calculations do not require all the values returned by a function or structure, programmers can [use an underscore](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) as the identifier for one or more returned items in the tuple declaration. If a variable’s identifier is an underscore, that variable is not usable elsewhere in the code, such as in comparisons or arithmetic expressions.

For example, if we do not require the product value returned by our calcSumAndProduct() function, we can replace the hlProduct variable with _ in our declared tuple:

```
// Declare a tuple with `_` as the second identifier, signifying that the script does not use the second returned value.
// The `_` identifier in this tuple is *not* usable elsewhere in the code.
[hlSum, _] = calcSumAndProduct(high, low)
```

In the above examples, the resulting tuple contains two items of the same type (“float”). However, Pine does not restrict tuples to only one type; a single tuple can contain multiple items of different types. For example, the custom chartInfo() function below returns a five-item tuple containing “int”, “float”, “bool”, “color”, and “string” values:

```
//@function Returns information about the current chart.
chartInfo() =>
    //@variable The first visible bar's UNIX time value.
    int firstVisibleTime = chart.left_visible_bar_time
    //@variable The `close` value at the `firstVisibleTime`.
    float firstVisibleClose = ta.valuewhen(ta.cross(time, firstVisibleTime), close, 0)
    //@variable Is `true` if the chart has a standard chart type; `false` otherwise.
    bool isStandard = chart.is_standard
    //@variable The foreground color of the chart.
    color fgColor = chart.fg_color
    //@variable The ticker ID of the current chart.
    string symbol = syminfo.tickerid
    // Return a tuple containing the values.
    [firstVisibleTime, firstVisibleClose, isStandard, fgColor, symbol]
```

## Tuples (cont. 2)

Scripts can also pass tuples to the expression parameter of request.*() functions, enabling them to retrieve multiple series from a single function call. A single call to [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) or another request.*() function that requests a tuple of data still counts as one data request, not multiple. See the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page to learn more about request.*() functions and the data that they can retrieve.

The following code snippet defines a roundedOHLC() function that returns a tuple of OHLC prices rounded to the nearest values that are divisible by the symbol’s minimum tick size. We use this function as the expression argument in a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call to retrieve a tuple containing the symbol’s rounded price values on the “1D” timeframe:

```
//@function Returns a tuple of OHLC values, rounded to the nearest tick.
roundedOHLC() =>
    [math.round_to_mintick(open), math.round_to_mintick(high), math.round_to_mintick(low), math.round_to_mintick(close)]

[op, hi, lo, cl] = request.security(syminfo.tickerid, "1D", roundedOHLC())
```

An alternative way to perform the same request is to pass the tuple of rounded values directly to the expression parameter of the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call. For example:

```
[op, hi, lo, cl] = request.security(
     syminfo.tickerid, "1D",
     [math.round_to_mintick(open), math.round_to_mintick(high), math.round_to_mintick(low), math.round_to_mintick(close)]
 )
```

Note that:
- Only the request.*() functions that have an expression parameter and the input.*() functions that include an options parameter support this argument format. No other functions can use tuples as arguments.
