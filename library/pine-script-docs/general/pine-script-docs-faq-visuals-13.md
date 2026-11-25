---
title: "Visuals: Using time"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Using time."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-14.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Using time.

## Using time

Drawing objects can also be positioned based on UNIX time values, by using [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time) for an object’s xloc parameter. The time values can be timestamps, or a bar’s open time, or any other calculated time.

By using time to position objects, there is no limitation as to how far into the future objects can display. Any valid timestamp positions the object accordingly.

There are some challenges to this method, however:
- Project a specific number of bars into the future using time can be complex. Failing to account for weekends and market holidays can lead to discrepancies in non-24/7 markets. For instance, trying to project 10 hourly bars ahead on a Friday evening might inadvertently position the object during a non-trading weekend slot.
- Bar [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) is based on UNIX time. When using raw date values, it’s important to consider both the exchange’s time zone and the user’s local settings. Discrepancies can arise due to time zone differences, leading to objects displaying in unexpected positions on the chart. This can be particularly confusing if users of the script are located in various time zones or if the script is used on symbols from exchanges in different regions.

For help in displaying objects a specific number of time units into the future, refer to the [Time Offset Calculation Framework](https://www.tradingview.com/script/5mZ7hV66-Time-Offset-Calculation-Framework-PineCoders-FAQ/) by Pinecoders.

## How can I keep only the last n number of drawings?

The two most robust and scalable ways to keep only the last n number of drawing objects are:
- Using the appropriate built-in *.all array.
- Adding drawings to an array and using the array as a queue.

NoteThe arguments of max_labels_count and the other max_*_count parameters in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) and [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statements represent approximate values. To maintain a precise number of active drawings, use one of the two methods explained below.

## Using a ​*.all​ array

The quickest and easiest method to limit the number of drawings displayed is to use the built-in *.all array for the drawing type. These arrays automatically contain all drawings of that type that currently display on the chart.

The *.all arrays are read-only. Scripts cannot change the arrays directly by pushing or shifting elements, but they can update or delete elements in the arrays. The following example script keeps a maximum of 10 labels on the chart. It gets the first label’s ID via the [array.first()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.first) function and then deletes that label with the [label.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.delete) function.

```
//@version=6
indicator("Limit labels using *.all", overlay = true)

const int LABEL_LIMIT = 10

label.new(bar_index, high, str.tostring(high))

if label.all.size() > LABEL_LIMIT
    label.all.first().delete()
```

Note that:
- The items in the array are in the order that they were drawn, so if a script displays drawings in a different order than it creates them, using a *.all array gives unpredictable results.
- Only built-in drawing types have *.all arrays available, so if a script uses [objects of user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) as containers for several drawings, using an array as a queue instead is the only option.
- When the script deletes a label, the label is also automatically removed from the [label.all](https://www.tradingview.com/pine-script-reference/v6/#var_label.all) array. By contrast, if a script adds drawings to an array manually, it must both remove the object from the array and delete it. In this case, [array.shift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.shift) is usually the best choice, because it removes the first value from an array and returns it for further manipulation.
