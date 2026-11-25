---
title: "Profiling and optimization: Profiling across configurations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Profiling across configurations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-18.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Profiling across configurations.

## Profiling across configurations

When a code's [time complexity](https://en.wikipedia.org/wiki/Time_complexity) is not constant or its execution pattern varies with its inputs, function arguments, or available data, it's often wise to profile the code across different configurations and data feeds for a more well-rounded perspective on its general performance.

For example, this simple script uses a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to calculate the sum of squared distances between the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price and lengthInput previous prices, then plots the square root of that sum on each bar. In this case, the lengthInput directly impacts the calculation's runtime since it determines the number of times the loop executes its local code:

```
//@version=6
indicator("Profiling across configurations demo")

//@variable The number of previous bars in the calculation. Directly affects the number of loop iterations.
int lengthInput = input.int(25, "Length", 1)

//@variable The sum of squared distances from the current `close` to `lengthInput` past `close` values.
float total = 0.0

// Look back across `lengthInput` bars and accumulate squared distances.
for i = 1 to lengthInput
    float distance = close - close[i]
    total += distance * distance

// Plot the square root of the `total`.
plot(math.sqrt(total))
```

Let's try profiling this script with different lengthInput values. First, we'll use the default value of 25. The Profiler's results for this specific run show that the script completed 20,685 executions in about 96.7 milliseconds:

Here, we've increased the input's value to 50 in the script's settings. The results for this run show that the script's total runtime was 194.3 milliseconds, close to twice the time from the previous run:

## Profiling across configurations (cont. 1)

In the next run, we changed the input's value to 200. This time, the Profiler's results show that the script finished all executions in approximately 0.8 seconds, around four times the previous run's time:

We can see from these observations that the script's runtime appears to scale linearly with the lengthInput value, excluding other factors that may affect performance, as one might expect since the bulk of the script's calculations occur within the loop and the input's value controls how many times the loop must execute.

TipProfiling each configuration more than once helps reduce the impact of outliers while assessing how a script’s performance varies with its inputs or data. See the [Repetitive profiling](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section below for more information.
