---
title: "Techniques: How can I optimize Pine Script code?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I optimize Pine Script code?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-14.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I optimize Pine Script code?.

## How can I optimize Pine Script code?

Optimizing Pine Script code can make scripts run faster and use less memory. For large or complex scripts, optimization can avoid scripts reaching the [computational limits](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md).

The [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) analyzes all significant code in a script and displays how long each line or block takes to run. Before optimizing code, run the Pine Profiler to identify which parts of the code to optimize first. The Pine Profiler section of the User Guide contains an extensive discussion of [how to optimize code](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md). In addition, consider the following tips:
- Use strategy scripts only to model trades. Otherwise, use indicator scripts, which are faster.
- Become familiar with the Pine [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) to structure code effectively.
- Declare variables with the [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) keyword when initialization involves time-consuming operations like complex functions, arrays, objects, or string manipulations.
- Keep operations on strings to a necessary minimum, because they can be more resource-intensive than operations on other types.

## How can I optimize Pine Script code? (cont. 1)

- Using built-in functions is usually faster than writing custom functions that do the same thing. Sometimes, alternative logic can be more efficient than using standard functions. For example, use a persistent variable when an event occurs, to avoid using [ta.valuewhen()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.valuewhen), as described in the FAQ entry [How can I save a value when an event occurs?](by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md). Or save the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) when a condition occurs to avoid using [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince), as described in the FAQ entry [How to remember the last time a condition occurred?](by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md).

## How can I access a stock’s financial information?

In Pine, the [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial) function can directly request financial data.

On the chart, users can open financial indicators in the “Financials” section of the “Indicators, Metrics & Strategies” window.

## How can I find the maximum value in a set of events?

Finding the maximum value of a variable that has a meaningful value on every bar, such as the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) or [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) in price, is simple, using the [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) function.

However, if the values do not occur on every bar, we must instead store each value when it occurs and then find the maximum. The most flexible way to do this is by using an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md).

The following example script stores pivot highs in a fixed-length array. The array is managed as a [queue](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md): the script adds new pivots to the end, and removes the oldest element from the array. To identify the highest value among the stored pivots, we use the [array.max()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.max) function and plot this maximum value on the chart. Additionally, we place markers on the chart to indicate when the pivots are detected, and the bars where the pivots occurred. By definition, these points are not the same, because a pivot is only confirmed after a certain number of bars have elapsed.
