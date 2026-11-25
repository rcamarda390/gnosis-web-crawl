---
title: "Debugging: Extracting data from local scopes (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Extracting data from local scopes (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-27.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Extracting data from local scopes (cont. 1).

## Extracting data from local scopes (cont. 1)

```
//@version=6
indicator("Extracting from local scopes initial demo", overlay = true)

//@variable The number of bars in the `customMA()` calculation.
int lengthInput = input.int(50, "Length", 2)

//@function      Calculates a moving average that changes only when `source` is outside the first and third quartiles.
//@param source  The series of values to process.
//@param length  The number of bars in the quartile calculation.
//@returns       The adaptive moving average value.
customMA(float source, int length) =>
    //@variable The custom moving average.
    var float result = na
    // Calculate the 25th and 75th `source` percentiles (first and third quartiles) over `length` bars.
    float q1 = ta.percentile_linear_interpolation(source, length, 25)
    float q3 = ta.percentile_linear_interpolation(source, length, 75)
    //@variable The distance from `source` to its interquartile range.
    float outerRange = 0.0
    // Calculate the `outerRange` value when `source` is not `na`.
    if not na(source)
        float upperRange = source - q3
        float lowerRange = q1 - source
        outerRange := math.max(upperRange, lowerRange, 0.0)
    //@variable The total range of `source` values over `length` bars.
    float totalRange = ta.range(source, length)
    //@variable Half the ratio of the `outerRange` to the `totalRange`.
    float alpha = 0.5 * outerRange / totalRange
    // Mix the `source` with the `result` based on the `alpha` value.
    result := (1.0 - alpha) * nz(result, source) + alpha * source
    // Return the `result`.
    result

//@variable The `customMA()` of `close` over `lengthInput` bars.
float maValue = customMA(close, lengthInput)

// Plot the `maValue`.
plot(maValue, "Custom MA", color.blue, 3)
```

#### Extraction using return expressions

## Extracting data from local scopes (cont. 2)

In Pine Script, any [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) call, [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), or [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) returns the result of the final expression or nested structure within its local scope. Scripts can use these structures’ returned results, excluding [void](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), by assigning them to variables declared in the outer scope.

When debugging functions and conditional structures that contain multiple local variables, a common technique to extract data from their scopes is to return [tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) containing the data that requires inspection.

Here, we’ve modified the [previous](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) example script’s customMA() function to return a tuple containing values calculated from the local scopes. With this change, the script can call the function with a tuple declaration to make all the data available to the global scope. The script plots the q1Dbg and q3Dbg values, highlights the background when alphaDbg is 0, and uses [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) to display a formatted string containing all the extracted data in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane:
