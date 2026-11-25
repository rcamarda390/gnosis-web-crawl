---
title: "User-defined functions: Multiline functions (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Multiline functions (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-6.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Multiline functions (cont. 1).

## Multiline functions (cont. 1)

In the following example, we modified the second script from the [Single-line functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section to define an equivalent zScore() function using the multiline format. The function’s [variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) and return expression are now on separate indented lines, and we’ve added comments inside the body to describe the function’s calculations:

```
//@version=6
indicator("Multiline function demo")

//@function Calculates the z-score of a `source` series over `length` bars.
zScore(float source, int length) =>
    // Calculate the mean and standard deviation of the series.
    float mean = ta.sma(source, length)
    float sd   = ta.stdev(source, length)
    // Compute the z-score using the `mean` and `sd` values, and return the result.
    (source - mean) / sd

//@variable The 20-bar z-score of `close` values.
float osc = zScore(close, 20)

// Plot the `osc` series as color-coded columns.
plot(osc, "Z-score", osc > 0 ? color.green : color.red, style = plot.style_columns)
```

Note that:
- We added the [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) keyword to the mean and sd declarations to declare their [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in the code. The keyword is optional in both variable declarations because the compiler can determine the correct types from the assigned values, but including it helps promote readability.

Programmers often define multiline functions to encapsulate complex or logical tasks involving [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) or [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md). If the final part of a function’s body contains one of these structures, a call to the function returns the result of evaluating that structure.

## Multiline functions (cont. 2)

For example, the smoothMedian() function in the script below calculates the median of a source series over length bars, then smooths the result using a moving average specified by the avgType parameter. The function compares the avgType value in a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statement to select the type of average that it returns. The script calls the function to calculate the median of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values over 10 bars, smoothed by an [EMA](https://www.tradingview.com/support/solutions/43000592270-exponential-moving-average/) with the same length, and then plots the result on the chart:

```
//@version=6
indicator("Multiline function with conditional structure demo", overlay = true, behind_chart = false)

//@function Calculates the median of `source` over `length` bars, then returns a moving average of the median.
smoothMedian(float source, int length, string avgType = "ema") =>

    //@variable The median of the `source` series.
    float median = ta.median(source, length)

    // Calculate the EMA, SMA, and WMA of `median`.
    float ema = ta.ema(median, length)
    float sma = ta.sma(median, length)
    float wma = ta.wma(median, length)

    // Return `ema`, `sma`, or `wma`, depending on the `avgType` value.
    switch avgType
        "ema" => ema
        "sma" => sma
        "wma" => wma

//@variable The EMA of the 10-bar median of `close` values.
float medSmooth = smoothMedian(close, 10)

// Plot the `medSmooth` series as a color-coded line.
plot(medSmooth, "Smoothed median", close > medSmooth ? color.teal : color.maroon, 3)
```

## Multiline functions (cont. 3)

Note that:
- The smoothMedian() call in this example does not supply an argument to the avgType parameter. Specifying an argument is optional, because the parameter declaration includes a default argument ("ema").
- We included empty lines between each section for readability. The lines that follow an empty line are considered part of the function as long as they are indented correctly.
