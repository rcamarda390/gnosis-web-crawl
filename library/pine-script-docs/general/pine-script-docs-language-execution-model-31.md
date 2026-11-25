---
title: "Execution model: Time series (cont. 14)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Time series (cont. 14)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-32.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Time series (cont. 14).

## Time series (cont. 14)

```
//@version=6
indicator("Local historical references demo")

//@function  Returns `color.blue` if `source` is above its last committed value; `color.orange` otherwise.
//           For consistent results, this function should execute on *every bar*, because it uses the
//           history-referencing operator on the `source` series.
//
//           Even if the argument supplied to `source` comes from a global variable, the `source` parameter remains
//           part of the function's *local scope*. The system maintains a *separate historical buffer* for the `source`
//           series in each function call instance. The buffer contains only the committed `source` values from the bars
//           where the function call occurs. If the call does not occur on a bar, the buffer for `source` contains
//           **no new data** for that bar.
upDownColor(float source) =>
    source > source[1] ? color.blue : color.orange

//@variable The value by which to divide the `bar_index` value.
int divisorInput = input.int(5, "Divisor", 1)

//@variable The remainder of dividing `bar_index` by `divisorInput`.
float remainder = bar_index % divisorInput

//@variable Is `color.gray` if `remainder` equals 0, and the result of `upDownColor(remainder)` otherwise.
//          The `upDownColor()` call does not execute on every bar. Therefore, it does *not* always compare the
//          `remainder` value from one bar back to calculate the color. Instead, the function compares the current
//          `remainder` to the value from the last bar where `remainder` is nonzero.
color plotColor = remainder == 0 ? color.gray : upDownColor(remainder)

// Plot the `remainder` series and color it using `plotColor`. The plot is orange after each bar where `remainder == 0`,
// because the `upDownColor()` function call does not have data for that bar to use in its logic.
plot(remainder, "Remainder", plotColor, 5)
```

## Time series (cont. 15)

The script behaves this way because upDownColor() uses the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) on the source series, which is local to the function’s scope, and the script does not call the function on every execution. When the value of remainder is zero, the first expression in the ternary condition evaluates to true, and therefore the second branch of the ternary expression, which contains the function call, does not execute.

The compiler issues the following warning about the function directly in the Pine Editor:

```

The function `upDownColor()` should be called on each calculation for consistency. It is recommended to extract the call from the ternary operator or from the scope.
```

The runtime system maintains a separate [historical buffer](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) for the local source series, but it cannot update that buffer unless the script calls the function. On each bar where remainder is 0, the call does not occur, and the system has no new value to commit to the time series. Therefore, the source buffer does not contain a value for that bar. On the bar that follows, the local expression source[1] refers to the source value from the last bar where the upDownColor() call occured – two bars back – and not the value of remainder from the previous bar. Because the value from two bars back is higher than the current value, the returned color is [color.orange](https://www.tradingview.com/pine-script-reference/v6/#const_color.orange) instead of [color.blue](https://www.tradingview.com/pine-script-reference/v6/#const_color.blue).
