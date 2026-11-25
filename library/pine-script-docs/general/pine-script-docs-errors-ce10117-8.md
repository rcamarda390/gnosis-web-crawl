---
title: "pine-script-docs errors--CE10117: Removing unused code"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Removing unused code."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-9.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Removing unused code.

## Removing unused code

As the compiler translates a script, it verifies which parts of the code affect the script’s outputs, such as [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md), [drawings](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), [strategy orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), and [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md). If the script contains code that does not affect any outputs, the compiler recognizes that the code is unused and automatically discards tokens for it in the IL translation. Therefore, manually removing unused code does not reduce a script’s compiled size.

NoteThis optimization also applies to unused [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md). However, some of the data from input.*() function calls is processed separately from a script’s IL translation. Therefore, if an input is unused, it still appears in the script’s “Settings/Inputs” tab, but it does not affect the script’s IL token count.

The following example script contains a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) that creates an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) of simple moving averages over a range of specified lengths. It calls the function to create an array containing averages of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values over 2 to 50 bars, then uses the results to calculate a custom oscillator. However, the script does not use this code in any outputs; the only output from this script is a single plot(close) call:

## Removing unused code (cont. 1)

```
//@version=6
indicator("Removing unused code demo")

//#region
// None of the code in this region contributes to any script output, such as a plot, drawing, or log.
// Therefore, the compiler automatically *discards* it while translating the script.

//@function         Calculates simple moving averages of a `source` series over a range of lengths.
//@param source     The series of values to process.
//@param minLength  The length of the shortest SMA.
//@param maxLength  The length of the longest SMA.
//@returns          The ID of an array containing each calculated SMA, from shortest to longest.
calcSMAs(float source, float minLength, float maxLength) =>
    var array<float> result = array.new<float>()
    float total = ta.cum(source)
    result.clear()
    for length = minLength to maxLength
        float sum = total - total[length]
        float sma = sum / length
        result.push(sma)
    result

//@variable References an array of SMAs over 2 to 50 bars.
array<float> smas = calcSMAs(close, 2, 50)

//@variable The average of all SMA values in the array.
float avgSMA = smas.avg()
//@variable The standard deviation of all values in the array.
float dev = smas.stdev()
//@variable The distance from the shortest SMA to the average SMA, relative to the standard deviation.
float osc = (smas.first() - avgSMA) / dev
//#endregion

// This `plot()` call is the *only* code that generates an output, and it does not depend on the code above.
plot(close)
```

The compiler recognizes that the user-defined function and all related calculations are unused by the script’s outputs, so it excludes tokens for that code in the IL translation. Consequently, after this transformation, the script above has the same compiled result as the following script:

```
//@version=6
indicator("Removing unused code demo")
plot(close)
```
