---
title: "Profiling and optimization: Avoiding redrawing (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Avoiding redrawing (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-26.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Avoiding redrawing (cont. 1).

## Avoiding redrawing (cont. 1)

The script uses a separate [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to iterate across the [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and update the drawings on each execution. It recreates the [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) in the redrawnBoxes array using [box.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.delete) and [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new), whereas it directly modifies the properties of the [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) in the updatedBoxes array using [box.set_lefttop()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_lefttop) and [box.set_rightbottom()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_rightbottom). Both approaches achieve the same visual result. However, the latter is more efficient:

## Avoiding redrawing (cont. 2)

```
//@version=6
indicator("Avoiding redrawing demo")

//@variable An array of `box` IDs deleted with `box.delete()` and redrawn with `box.new()` on each execution.
var array<box> redrawnBoxes = array.new<box>()
//@variable An array of `box` IDs with properties that update across executions update via `box.set*()` functions.
var array<box> updatedBoxes = array.new<box>()

// Populate both arrays with 25 elements on the first bar.
if barstate.isfirst
    for i = 1 to 25
        array.push(redrawnBoxes, box(na))
        array.push(updatedBoxes, box.new(na, na, na, na))

for i = 0 to 24
    // Calculate coordinates.
    int x = bar_index - i
    float y = close[i + 1] - close
    // Get the `box` ID from each array at the `i` index.
    box redrawnBox = redrawnBoxes.get(i)
    box updatedBox = updatedBoxes.get(i)
    // Delete the `redrawnBox`, create a new `box` ID, and replace that element in the `redrawnboxes` array.
    box.delete(redrawnBox)
    redrawnBox := box.new(x - 1, y, x, 0.0)
    array.set(redrawnBoxes, i, redrawnBox)
    // Update the properties of the `updatedBox` rather than redrawing it.
    box.set_lefttop(updatedBox, x - 1, y)
    box.set_rightbottom(updatedBox, x, 0.0)
```

The results from [profiling this script](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) show that line 24, which contains the [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) call, is the heaviest line in the [code block](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) that executes on each bar, with a runtime close to double the combined time spent on the [box.set_lefttop()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_lefttop) and [box.set_rightbottom()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_rightbottom) calls on lines 27 and 28:

## Avoiding redrawing (cont. 3)

Note that:
- The number of executions shown for the loop's local code is 25 times the number shown for the code in the script's global scope, as each execution of the loop statement triggers 25 executions of the local block.
- This script updates its drawings over all bars in the chart's history for testing purposes. However, it does not actually need to execute all these historical updates since users will only see the final result from the last historical bar and the changes across realtime bars. See the [next section](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) to learn more.
