---
title: "Profiling and optimization: Storing calculated values (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Storing calculated values (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-30.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Storing calculated values (cont. 4).

## Storing calculated values (cont. 4)

```
//@version=6
indicator("Storing calculated values demo", overlay = true)

//@variable The number of bars in the weighted average calculation.
int lengthInput = input.int(50, "Length", 1, 5000)
//@variable Window coefficient.
float coefInput = input.float(0.5, "Window coefficient", 0.0, 1.0, 0.01)

//@variable An array that stores the `weight` values calculated on the first chart bar.
var array<float> weights = array.new<float>()

//@variable The sum of weighted `close` prices.
float numerator = 0.0
//@variable The sum of weights. The script now only calculates this value on the first bar.
var float denominator = 0.0

//@variable The angular step in the cosine calculation.
float step = 2.0 * math.pi / lengthInput

// Populate the `weights` array and calculate the `denominator` only on the first bar.
if barstate.isfirst
    for i = 0 to lengthInput - 1
        float weight = coefInput - (1 - coefInput) * math.cos(step * i)
        array.push(weights, weight)
        denominator += weight
// Calculate the `numerator` on each bar using the stored `weights`.
for [i, w] in weights
    numerator += close[i] * w

// Plot the weighted average result.
plot(numerator / denominator, "Weighted average", color.purple, 3)
```

With this optimized structure, the [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) show that our modified script with a high lengthInput value of 2500 took about 5.9 seconds to calculate across the same data, about half the time of our previous version:

## Storing calculated values (cont. 5)

Note that:
- Although we've significantly improved this script's performance by saving its execution-invariant values to variables, it does still involve a higher computational cost with large lengthInput values due to the remaining loop calculations that execute on each bar.
- Another, more advanced way one can further enhance this script's performance is by storing the weights in a single-row [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) on the first bar, using an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) as a [queue](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) to hold recent [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values, then replacing the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop with a call to [matrix.mult()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.mult). See the [Matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) page to learn more about working with matrix.*() functions.
