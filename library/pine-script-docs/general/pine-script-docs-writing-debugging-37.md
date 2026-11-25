---
title: "Debugging: Debugging collections (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Debugging collections (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-36.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-38.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Debugging collections (cont. 7).

## Debugging collections (cont. 7)

Note that:
- It is not possible to obtain all properties from drawing objects. For example, there is no built-in method to retrieve a label’s color. Some other types, such as [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), do not have *.get_*() methods. If an object’s properties are not directly accessible, programmers can create separate variables for the arguments of the drawing’s *.new() or *.set_*() function, and then use those variables for debugging.
- In the above image, the logs show that the [label.all](https://www.tradingview.com/pine-script-reference/v6/#var_label.all) array contains 55 elements. By default, Pine limits the number of labels to approximately 50, but the precise number of active labels varies. Programmers can increase the label drawing limit using the max_labels_count parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

## Debugging objects of UDTs

[User-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) define the structures of [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md). Objects contain a fixed set of fields, where each field can hold a separate value or reference to another specified type, even to another instance of the same user-defined type.

Because UDT objects can organize values and references to an arbitrary number of various different types, Pine does not have a built-in method to convert UDT objects to strings. Instead, to debug these structures, programmers must retrieve data from each field that requires inspection.

The following example defines a custom Data type with three fields. The first two fields reference [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) that hold successive price and time values. The third field specifies the number of bars between each new data sample. The script creates a new object of this type with a randomized length field on the first bar, then updates its arrays on bars whose [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) values are divisible by that field.

The script uses [array.covariance()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.covariance) and [array.variance()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.variance) on the object’s prices and times arrays to calculate a time-based slope of the collected data, and then plots the result on the chart:
