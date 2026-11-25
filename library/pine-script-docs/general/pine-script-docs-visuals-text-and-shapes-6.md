---
title: "Text and shapes: Labels"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Labels."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-7.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Labels.

## Labels

Labels are only available in v4 and higher versions of Pine Script. They work very differently than [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape).

Labels are objects, like [lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), or [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md). Like them, they are referred to using an ID, which acts like a pointer. Label IDs are of “label” type. As with other objects, labels IDs are “time series” and all the functions used to manage them accept “series” arguments, which makes them very flexible.

NoteThe Supercharts interface features a set of drawing tools that enable users to draw on the chart using mouse actions. Although some of those drawings might resemble the outputs of a script’s drawing objects, it’s crucial to understand that they are unrelated entities. Scripts cannot interact with the chart’s drawing tools. Additionally, mouse actions do not directly affect a script’s drawing objects.

Labels are advantageous because:
- They allow “series” values to be converted to text and placed on charts. This means they are ideal to display values that cannot be known before time, such as price values, support and resistance levels, of any other values that your script calculates.
- Their positioning options are more flexible that those of the plot*() functions.
- They offer more display modes.
- Contrary to plot*() functions, label-handling functions can be inserted in conditional or loop structures, making it easier to control their behavior.
- You can add tooltips to labels.

## Labels (cont. 1)

One drawback to using labels versus [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) is that you can only draw a limited quantity of them on the chart. The default is ~50, but you can use the max_labels_count parameter in your [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement to specify up to 500. Labels, like [lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), are managed using a garbage collection mechanism which deletes the oldest ones on the chart, such that only the most recently drawn labels are visible.

Your toolbox of built-ins to manage labels are all in the label namespace. They include:
- [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) to create labels.
- label.set_*() functions to modify the properties of an existing label.
- label.get_*() functions to read the properties of an existing label.
- [label.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.delete) to delete labels
- The [label.all](https://www.tradingview.com/pine-script-reference/v6/#var_label.all) array which always contains the IDs of all the visible labels on the chart. The array's size will depend on the maximum label count for your script and how many of those you have drawn. aray.size(label.all) will return the array's size.
