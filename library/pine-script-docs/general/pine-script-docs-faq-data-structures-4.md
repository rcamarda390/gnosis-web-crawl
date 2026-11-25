---
title: "Data structures: What’s the difference between a series and an array?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: What’s the difference between a series and an array?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-5.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: What’s the difference between a series and an array?.

## What’s the difference between a series and an array?

In Pine Script, [“series”](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) variables are calculated on each bar. Historical values cannot change. Series values can change during the open realtime bar, but when the bar closes, the value for that bar becomes fixed and immutable. These fixed values are automatically indexed for each bar. Scripts can access values from previous bars by using the [ [] history-referencing operator](/pine-script-docs/language/operators/#-history-referencing-operator) to go back one or more bars.

Where “series” variables are strictly time-indexed, and the historical values are created automatically, [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) are created, filled, and manipulated arbitrarily by a script’s logic. Programmers can change the size of arrays dynamically by using functions that [insert or remove elements](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md). Any element in an array can also be altered using the [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set) function.

The concept of [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) is a fundamental aspect of Pine Script. Its series-based [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) processes scripts bar-by-bar. This built-in behavior mimics looping, allowing a series to track values, accumulate totals, or perform calculations across a sequence of data on each bar.

Simple calculations can thus be done efficiently using “series” variables. Using arrays for similar tasks requires manually creating a dataset, managing its size, and using loops to process the array’s contents, which can be far less efficient.

## What’s the difference between a series and an array? (cont. 1)

Arrays, of course, can do many things that series variables cannot. Scripts can use arrays to store a fixed set of values, collect complex data such as objects of user-defined types, manage drawing instances for visual display, and more. In general, use arrays to handle data that doesn’t fit the time series model, or for complex calculations. Arrays can also mimic series by creating custom datasets, as in the [getSeries](https://www.tradingview.com/script/Bn7QkdZR-getSeries/) library.

NoteAn array itself is part of a series. Scripts can reference the previous committed states of any array by using the history-referencing operator. See the [History referencing](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section of the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) page for more information.
