---
title: "Profiling and optimization: Storing calculated values (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Storing calculated values (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-29.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Storing calculated values (cont. 1).

## Storing calculated values (cont. 1)

```
//@version=6
indicator("Storing calculated values demo", overlay = true)

//@variable The number of bars in the weighted average calculation.
int lengthInput = input.int(50, "Length", 1, 5000)
//@variable Window coefficient.
float coefInput = input.float(0.5, "Window coefficient", 0.0, 1.0, 0.01)

//@variable The sum of weighted `close` prices.
float numerator = 0.0
//@variable The sum of weights.
float denominator = 0.0

//@variable The angular step in the cosine calculation.
float step = 2.0 * math.pi / lengthInput
// Accumulate weighted sums.
for i = 0 to lengthInput - 1
    float weight = coefInput - (1 - coefInput) * math.cos(step * i)
    numerator += close[i] * weight
    denominator += weight

// Plot the weighted average result.
plot(numerator / denominator, "Weighted average", color.purple, 3)
```

After [profiling](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) the script's performance over our chart's data, we see that it took about 241.3 milliseconds to calculate the default 50-bar average across 20,155 chart updates, and the critical code with the highest impact on the script's performance is the loop [block](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) that starts on line 17:

Since the number of loop iterations depends on the lengthInput value, let's test how its runtime scales with [another configuration](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) requiring heavier looping. Here, we set the value to 2500. This time, the script took about 12 seconds to complete all of its executions:

## Storing calculated values (cont. 2)

Now that we've pinpointed the script's high-impact code and established a benchmark to improve, we can inspect the critical code block to identify optimization opportunities. After examining the calculations, we can observe the following:
- The only value that causes the weight calculation on line 18 to vary across loop iterations is the loop index. All other values in its calculation remain consistent. Consequently, the weight calculated on each loop iteration does not vary across chart bars. Therefore, rather than calculating the weights on every update, we can calculate them once, on the first bar, and store them in a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) for future access across subsequent script executions.
- Since the weights never change, the resulting denominator never changes. Therefore, we can add the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to the [variable declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) and only calculate its value once to reduce the number of executed addition assignment ([+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=)) operations.
- Unlike the denominator, we cannot store the numerator value to simplify its calculation since it consistently changes over time.

## Storing calculated values (cont. 3)

In the modified script below, we've added a weights variable to reference an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) that stores each calculated weight. This variable and the denominator both include the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword in their declarations, meaning the values assigned to them will persist throughout all script executions until explicitly reassigned. The script calculates their values using a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that executes only on the [first chart bar](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md). Across all other bars, it calculates the numerator using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop that references the saved values from the weights array:
