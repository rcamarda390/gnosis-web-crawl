---
title: "Profiling and optimization: Using built-ins (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Using built-ins (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-22.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Using built-ins (cont. 4).

## Using built-ins (cont. 4)

Note that:
- In many scenarios, a script's runtime can benefit from using built-ins where applicable. However, the relative performance edge achieved from using built-ins depends on a script's high-impact code and the specific built-ins used. In any case, one should always [profile their scripts](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), preferably [several times](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), when exploring optimized solutions.
- The calculations performed by the functions in this example also depend on the sequence of the chart's data. Therefore, programmers can gain further insight into their general performance by profiling the script across [different datasets](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) as well.

## Reducing repetition

The Pine Script compiler can automatically simplify some types of [repetitive code](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) without a programmer's intervention. However, this automatic process has its limitations. If a script contains repetitive calculations that the compiler cannot reduce, programmers can reduce the repetition manually to improve their script's performance.

For example, this script contains a valuesAbove() [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) that counts the number of elements in an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) above the element at a specified index. The script plots the number of values above the element at the last index of a data array with a calculated plotColor. It calculates the plotColor within a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure that calls valuesAbove() in all 10 of its conditional expressions:

## Reducing repetition (cont. 1)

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

//@variable Returns `color.purple` with a varying transparency based on the `valuesAbove()`.
color plotColor = switch
    data.valuesAbove(99) <= 10  => color.new(color.purple, 90)
    data.valuesAbove(99) <= 20  => color.new(color.purple, 80)
    data.valuesAbove(99) <= 30  => color.new(color.purple, 70)
    data.valuesAbove(99) <= 40  => color.new(color.purple, 60)
    data.valuesAbove(99) <= 50  => color.new(color.purple, 50)
    data.valuesAbove(99) <= 60  => color.new(color.purple, 40)
    data.valuesAbove(99) <= 70  => color.new(color.purple, 30)
    data.valuesAbove(99) <= 80  => color.new(color.purple, 20)
    data.valuesAbove(99) <= 90  => color.new(color.purple, 10)
    data.valuesAbove(99) <= 100 => color.new(color.purple, 0)

// Plot the number values in the `data` array above the value at its last index.
plot(data.valuesAbove(99), color = plotColor, style = plot.style_area)
```

The [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) for this script show that it spent about 2.5 seconds executing 21,201 times. The code regions with the highest impact on the script's runtime are the [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop within the valuesAbove() local scope starting on line 8 and the [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) block that starts on line 21:
