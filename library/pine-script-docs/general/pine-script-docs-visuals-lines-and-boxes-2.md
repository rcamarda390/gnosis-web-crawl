---
title: "Lines and boxes: Introduction (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Introduction (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-3.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Introduction (cont. 2).

## Introduction (cont. 2)

- There are limits on the number of these objects that a script can reference and display on the chart. A single script instance can display up to 500 lines, 500 boxes, and 100 polylines. Users can specify the maximum number allowed for each type via the max_lines_count, max_boxes_count, and max_polylines_count parameters of the script's [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. If unspecified, the default is ~50. As with [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) and [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) types, lines, boxes, and polylines utilize a garbage collection mechanism that deletes the oldest objects on the chart when the total number of drawings exceeds the script's limit.

NoteThe Supercharts interface features a set of drawing tools that enable users to draw on the chart using mouse actions. Although some of those drawings might resemble the outputs of a script’s drawing objects, it’s crucial to understand that they are unrelated entities. Scripts cannot interact with the chart’s drawing tools. Additionally, mouse actions do not directly affect a script’s drawing objects.

## Lines

The built-ins in the line.* namespace control the creation and management of [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) objects:
- The [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) function creates a new line.
- The line.set_*() functions modify line properties.
- The line.get_*() functions retrieve values from a line instance.
- The [line.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.copy) function clones a line instance.
- The [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete) function deletes an existing line instance.
- The [line.all](https://www.tradingview.com/pine-script-reference/v6/#var_line.all) variable references a read-only [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing the IDs of all lines displayed by the script. The array's size depends on the max_lines_count of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement and the number of lines the script has drawn.

Scripts can call line.set_*(), line.get_*(), [line.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.copy), and [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete) built-ins as functions or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md).
