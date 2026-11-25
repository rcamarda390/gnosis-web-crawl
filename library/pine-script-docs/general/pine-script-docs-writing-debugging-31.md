---
title: "Debugging: Inspecting loops (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Inspecting loops (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-32.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Inspecting loops (cont. 2).

## Inspecting loops (cont. 2)

```
//@version=6
indicator("Collecting loop information demo", "Average ROC", max_labels_count = 500)

//@variable The number of bars in the calculation.
int lookbackInput = input.int(20, "Lookback", 1)

//@variable An array containing the `roc` value from each loop iteration.
array<float> debugValues = array.new<float>()
//@variable A string containing information about the `roc` value on each iteration.
string logText = ""

//@variable The average ROC of `close` over lags from 1 to `lookbackInput` bars.
float aroc = 0.0

// Calculation loop.
for length = 1 to lookbackInput
    //@variable The `close` value `length` bars ago.
    float pastClose = close[length]
    //@variable The `close` rate of change over `length` bars.
    float roc = (close - pastClose) / pastClose
    // Add the `roc` to `aroc`.
    aroc += roc

    // Concatenate a new "string" representation with the `debugText`.
    logText += "\nlength: " + str.tostring(length) + ", roc: " + str.tostring(roc)
    // Push the `roc` value into the `debugValues` array.
    array.push(debugValues, roc)

// Divide `aroc` by the `lookbackInput`.
aroc /= lookbackInput

// Plot the `aroc`.
plot(aroc, "aroc", color.blue, 3)

// Log the `logText` in the Pine Logs pane when the bar is confirmed.
if barstate.isconfirmed
    log.info(logText)

// Draw a label with a tooltip containing a "string" representation of the `debugValues` array.
label.new(bar_index, aroc, color = color.new(color.blue, 70), tooltip = str.tostring(debugValues))

// Plot the `roc` values from the first and last iteration.
plot(array.first(debugValues), "First iteration roc", color.new(color.teal, 50), 2)
plot(array.last(debugValues), "Last iteration roc", color.new(color.maroon, 50), 2)
```

## Inspecting loops (cont. 3)

Note that:
- Scripts can generate [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) and [drawings](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) directly from within a loop’s local scope. However, because loops usually execute their local code more than once, calling log.*() or [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) functions inside the scope can result in numerous logs or [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) per bar. Logging on each iteration helps trace execution patterns, but it also limits the number of historical bars with available debug data. See the next section, [Tracing loop executions](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), for an example.
- [Strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) can contain up to 40,960 characters, and large strings or repeated [concatenation](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) can impact a script’s performance. Therefore, extracting loop information with string concatenation is suitable for relatively small loops or inspecting specific variables. To extract large amounts of data from loops, use [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) instead.

#### Tracing loop executions

An alternative way to inspect a loop, without collecting information for use in the outer scope, is to add log.*() calls directly to the loop’s local block. Each iteration that activates the call results in a new message in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane, allowing programmers to trace the loop’s execution pattern in detail.
