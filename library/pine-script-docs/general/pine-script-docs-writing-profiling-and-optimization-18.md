---
title: "Profiling and optimization: Repetitive profiling"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Repetitive profiling."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-19.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Repetitive profiling.

## Repetitive profiling

The runtime resources available to a script vary over time. Consequently, the time it takes to evaluate a code region, even one with constant [complexity](https://en.wikipedia.org/wiki/Time_complexity), fluctuates across executions, and the cumulative performance results shown by the Profiler will vary with each independent script run.

Users can enhance their analysis by restarting a script several times and profiling each independent run. Averaging the results from each profiled run and evaluating the dispersion of runtime results can help users establish more robust performance benchmarks and reduce the impact of outliers (abnormally long or short runtimes) in their conclusions.

Incorporating a dummy input (i.e., an input that does nothing) into a script's code is a simple technique that enables users to restart it while profiling. The input will not directly affect any calculations or outputs. However, as the user changes its value in the script's settings, the script restarts and the Profiler re-analyzes the executed code.

For example, this script [queues](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) pseudorandom values with a constant seed through an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) with a fixed size, and it calculates and plots the [array.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.avg) value on each bar. For profiling purposes, the script includes a dummyInput variable with an [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) value assigned to it. The input does nothing in the code aside from allowing us to restart the script each time we change its value:

## Repetitive profiling (cont. 1)

```
//@version=6
indicator("Repetitive profiling demo")

//@variable An input not connected to script calculations. Changing its value in the "Inputs" tab restarts the script.
int dummyInput = input.int(0, "Dummy input")

//@variable An array of pseudorandom values.
var array<float> randValues = array.new<float>(2500, 0.0)

// Push a new `math.random()` value with a fixed `seed` into the `randValues` array and remove the oldest value.
array.push(randValues, math.random(seed = 12345))
array.shift(randValues)

// Plot the average of all elements in the `randValues` array.
plot(array.avg(randValues), "Pseudorandom average")
```

After the first script run, the Profiler shows that it took 308.6 milliseconds to execute across all of the chart's data:

Now, let's change the dummy input's value in the script's settings to restart it without changing the calculations. This time, it completed the same code executions in 424.6 milliseconds, 116 milliseconds longer than the previous run:

Restarting the script again yields another new result. On the third run, the script finished all code executions in 227.4 milliseconds, the shortest time so far:

After repeating this process several times and documenting the results from each run, one can manually calculate their average to estimate the script's expected total runtime:

AverageTime = (time1 + time2 + ... + timeN) / N

NoticeWhether profiling a single script run or multiple, it’s crucial to understand that results will vary. Averaging results across several profiled script runs can help programmers derive more stable performance estimates. However, those estimates do not necessarily indicate how the script will perform in the future.
