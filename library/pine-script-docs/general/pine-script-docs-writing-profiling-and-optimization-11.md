---
title: "Profiling and optimization: Interpreting profiled results (cont. 16)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Interpreting profiled results (cont. 16)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-12.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Interpreting profiled results (cont. 16).

## Interpreting profiled results (cont. 16)

When inspecting a profiled script's results, it's crucial to understand that not all code in a script necessarily impacts runtime performance. Some code has no direct performance impact, such as a script's declaration statement and [type](https://www.tradingview.com/pine-script-reference/v6/#kw_type) declarations. Other code regions with insignificant expressions, such as most input.*() calls, variable references, or [variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) without significant calculations, have little to no effect on a script's runtime. Therefore, the Profiler will not display performance results for these types of code.

Additionally, Pine scripts do not execute code regions that their outputs ([plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md), [drawings](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), etc.) do not depend on, as the compiler automatically removes them during translation. Since unused code regions have zero impact on a script's performance, the Profiler will not display any results for them.

The following example contains a barsInRange variable and a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that adds 1 to the variable's value for each historical [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price between the current [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) over lengthInput bars. However, the script does not use these calculations in its outputs, as it only [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price. Consequently, the script's compiled form discards that unused code and only considers the [plot(close)](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call.

## Interpreting profiled results (cont. 17)

The Profiler does not display any results for this script since it does not execute any significant calculations:

```
//@version=6
indicator("Unused code demo")

//@variable The number of historical bars in the calculation.
int lengthInput = input.int(100, "Length", 1)

//@variable The number of closes over `lengthInput` bars between the current bar's `high` and `low`.
int barsInRange = 0

for i = 1 to lengthInput
    //@variable The `close` price from `i` bars ago.
    float pastClose = close[i]
    // Add 1 to `barsInRange` if the `pastClose` is between the current bar's `high` and `low`.
    if pastClose > low and pastClose < high
        barsInRange += 1

// Plot the `close` price. This is the only output.
// Since the outputs do not require any of the above calculations, the compiled script will not execute them.
plot(close)
```

Note that:
- Although this script does not use the [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) from line 5 and discards all its associated calculations, the “Length” input will still appear in the script's settings, as the compiler does not completely remove unused [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md).

If we change the script to plot the barsInRange value instead, the declared variables and the [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop are no longer unused since the output depends on them, and the Profiler will now display performance information for that code:
