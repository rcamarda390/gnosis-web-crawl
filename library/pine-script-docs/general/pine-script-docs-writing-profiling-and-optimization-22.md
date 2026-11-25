---
title: "Profiling and optimization: Reducing repetition (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Reducing repetition (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-23.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Reducing repetition (cont. 2).

## Reducing repetition (cont. 2)

Notice that the number of executions shown for the local code within valuesAbove() is substantially greater than the number shown for the code in the script's global scope, as the script calls the method up to 11 times per execution, and the results for a [function’s local code](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) reflect the combined time and executions from each separate call:

Although each valuesAbove() call uses the same arguments and returns the same result, the compiler cannot automatically reduce this code for us during translation. We will need to do the job ourselves. We can optimize this script by assigning the value of data.valuesAbove(99) to a variable and reusing the value in all other areas requiring the result.

In the version below, we modified the script by adding a count variable to reference the data.valuesAbove(99) value. The script uses this variable in the plotColor calculation and the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call:

## Reducing repetition (cont. 3)

```
//@version=6
indicator("Reducing repetition demo")

//@function Counts the number of elements in `this` array above the element at a specified `index`.
method valuesAbove(array<float> this, int index) =>
    int result = 0
    float reference = this.get(index)
    for [i, value] in this
        if i == index
            continue
        if value > reference
            result += 1
    result

//@variable An array containing the most recent 100 `close` prices.
var array<float> data = array.new<float>(100)
data.push(close)
data.shift()

//@variable The number values in the `data` array above the value at its last index.
int count = data.valuesAbove(99)

//@variable Returns `color.purple` with a varying transparency based on the `valuesAbove()`.
color plotColor = switch
    count <= 10  => color.new(color.purple, 90)
    count <= 20  => color.new(color.purple, 80)
    count <= 30  => color.new(color.purple, 70)
    count <= 40  => color.new(color.purple, 60)
    count <= 50  => color.new(color.purple, 50)
    count <= 60  => color.new(color.purple, 40)
    count <= 70  => color.new(color.purple, 30)
    count <= 80  => color.new(color.purple, 20)
    count <= 90  => color.new(color.purple, 10)
    count <= 100 => color.new(color.purple, 0)

// Plot the `count`.
plot(count, color = plotColor, style = plot.style_area)
```

With this modification, the [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) show a significant improvement in performance, as the script now only needs to evaluate the valuesAbove() call once per execution rather than up to 11 separate times:

## Reducing repetition (cont. 4)

Note that:
- Since this script only calls valuesAbove() once, the [method’s](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) local code will now reflect the results from that specific call. See [this section](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) to learn more about interpreting profiled function and method call results.
