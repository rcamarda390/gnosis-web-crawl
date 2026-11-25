---
title: "Debugging: Inspecting loops"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Inspecting loops."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-31.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Inspecting loops.

## Inspecting loops

[Loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) are structures that execute a local code block repeatedly based on a counter ([for](https://www.tradingview.com/pine-script-reference/v6/#kw_for)), the contents of a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) ([for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in)), or a condition ([while](https://www.tradingview.com/pine-script-reference/v6/#kw_while)). These structures allow scripts to perform repetitive tasks without redundant lines of code.

Because loops can execute their local code multiple times, programmers must use techniques to track local variables across iterations to debug them effectively. As with other structures, there are many ways to inspect loops. These sections cover two helpful techniques: [collecting loop information](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) and [tracing loop executions](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md).

#### Collecting loop information

One of the most effective loop inspection techniques is to use [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) to gather information from the local scope on each iteration requiring inspection, then use the information in output functions after the loop terminates.

Let’s look at a simple loop debugging example using this technique. The following script calculates the average rate of change in the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price over lengths from 1 to lookbackInput bars inside a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop. It declares an aroc variable in the global scope, sums the rates of change inside the loop, and then divides the sum by the lookbackInput to calculate the average:

## Inspecting loops (cont. 1)

```
//@version=6
indicator("Collecting loop information demo", "Average ROC")

//@variable The number of past bars in the calculation.
int lookbackInput = input.int(20, "Lookback", 1)

//@variable The average ROC of `close` prices over each length from 1 to `lookbackInput` bars.
float aroc = 0.0

// Calculation loop.
for length = 1 to lookbackInput
    //@variable The `close` value `length` bars ago.
    float pastClose = close[length]
    //@variable The `close` rate of change over `length` bars.
    float roc = (close - pastClose) / pastClose
    // Add the `roc` to the `aroc` value.
    aroc += roc

// Divide `aroc` by the `lookbackInput` to get the average.
aroc /= lookbackInput

// Plot the `aroc` series.
plot(aroc, "aroc", color.blue, 3)
```

To debug the script’s loop and ensure it works as intended, we can collect data from the local scope on each iteration and pass the result to the available output functions after the loop ends. In the script version below, we demonstrate two extraction methods. The first declares a global logText variable and concatenates [formatted strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) containing each loop iteration’s length and roc values. The second declares a global rocArray variable and pushes each iteration’s roc value into the referenced [array](https://www.tradingview.com/pine-script-reference/v6/#type_array).

After terminating the loop, the script calls [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) to display the logText in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane if the bar is confirmed. It then displays a “string” representation of the rocArray inside [label](https://www.tradingview.com/pine-script-reference/v6/#fun_label) tooltips. Lastly, it shows the array’s first and last element values in all possible plot locations with the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function:
