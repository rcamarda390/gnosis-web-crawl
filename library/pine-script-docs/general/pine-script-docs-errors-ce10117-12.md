---
title: "pine-script-docs errors--CE10117: Shrinking or removing embedded data (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Shrinking or removing embedded data (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-13.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Shrinking or removing embedded data (cont. 4).

## Shrinking or removing embedded data (cont. 4)

The array in this example contains a series of square numbers, where the first element is 1 (1 * 1), the second is 4 (2 * 2), and so on. In other words, each element is the square of i + 1, where i refers to the element’s index. Therefore, we can reduce our script’s size by calculating the array’s values within a loop rather than defining them directly in the code.

The script version below creates a persistent array using an array.new<float>() call, then uses a loop to populate it on the first bar. On each iteration, the script calculates a square value, then calls the [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) function to push the value into the array. This version calculates the same results as the previous script, but its compiled size is substantially smaller because we avoided defining a long list of literal values. Additionally, this source code is visibly shorter and simpler to maintain:

## Shrinking or removing embedded data (cont. 5)

```
//@version=6
indicator("Shrinking embedded data demo", overlay = true)

//@variable References an array of weights calculated on the first bar. Each weight is a square number.
var array<float> fixedWeights = array.new<float>()
//@variable References a single-row matrix containing the elements of the `fixedWeights` array.
//          The script uses this matrix to calculate the dot product for the average's numerator.
var matrix<float> weightMatrix = matrix.new<float>()

// Populate the weight array and matrix on the first bar.
if barstate.isfirst
    // Although this loop executes over a fixed range and uses consistent operations,
    // the compiler does not embed all the calculated values into the translated code.
    // It includes only necessary tokens for the loop's logic, so the compiled size is much smaller.
    for i = 1 to 800
        float weight = i * i
        fixedWeights.push(weight)
    weightMatrix.add_row(0, fixedWeights)

//@variable References an array of consecutive `close` values.
var array<float> prices = array.new<float>(fixedWeights.size())
// Queue the current `close` value into the `prices` array on each bar.
prices.push(close)
prices.shift()

// Calculate and plot the weighted average.
float weightedAvg = weightMatrix.mult(prices).first() / fixedWeights.sum()
plot(weightedAvg, "Weighted average")
```

NoteWhen modifying code to reduce its compiled size, it’s also important to consider the impact that such changes have on a script’s runtime. For instance, populating an array using a loop requires more runtime resources than initializing an array from a list of constants. However, in our example above, we ensure that the script initializes and populates the array on the first bar only, thus minimizing the runtime impact. See the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page to learn more about writing performant code.
