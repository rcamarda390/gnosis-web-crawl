---
title: "Declaration statements: ​max_lines_count​, ​max_labels_count​, ​max_boxes_count​, and ​max_polylines_count​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​max_lines_count​, ​max_labels_count​, ​max_boxes_count​, and ​max_polylines_count​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-12.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​max_lines_count​, ​max_labels_count​, ​max_boxes_count​, and ​max_polylines_count​.

## ​max_lines_count​, ​max_labels_count​, ​max_boxes_count​, and ​max_polylines_count​

The max_lines_count, max_labels_count, max_boxes_count, and max_polylines_count parameters of the declaration statement limit the number of [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), and [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) drawing objects that the script can maintain in memory. As the script creates new objects of a given [drawing type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), the runtime system deletes the oldest drawings of that type as necessary if the number of active objects exceeds the script’s limit.

The max_lines_count, max_labels_count, and max_boxes_count parameters accept an “int” value from 1 to 500, and the max_polylines_count parameter accepts an “int” value from 1 to 100. The default for each parameter is 50.

NoteThe limits defined by these parameters are approximate. The maximum number of active drawings can vary slightly across bars. Programmers can precisely limit the number of active drawings by using the *.delete() functions (e.g., [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete)) on the elements of the built-in *.all array for each drawing type (e.g., [line.all](https://www.tradingview.com/pine-script-reference/v6/#var_line.all)).

See the [Line, box, polyline, and label limits](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page and the [Total number of objects](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section of the [Lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) page to learn more about drawing limits.

## ​calc_bars_count​

The calc_bars_count parameter of the declaration statement sets the default maximum number of most recent historical bars that the script can access for its calculations. It accepts an “int” value that is greater than or equal to 0.

If the value is 0 (default), the script executes on all the available bars in the dataset, starting from the first available bar. If the value is greater than 0, the script instead starts executions on the bar that is N bars before the latest available bar at loading time, or on the dataset’s first bar if the value exceeds the number of available bars. Additionally, a positive calc_bars_count argument adds a “Calculation” group with a “Calculated bars” input to the script’s “Settings/Inputs” tab, where users can adjust the number of historical bars available to the script without editing the source code.

The following example script plots the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series across a limited number of historical bars and all realtime bars. The [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement includes the argument calc_bars_count = 40, which forces the script to treat the last 40 historical bars as the only ones available in the dataset by default:

```
//@version=6

// The `calc_bars_count` argument in this declaration statement specifies that the script can use
// only the last 40 historical bars for its calculations by default. It also adds a "Calculated bars"
// input to the script's "Settings/Inputs" tab.
indicator("`calc_bars_count` demo", calc_bars_count = 40)

// Plot the `close` series on the specified number of recent historical bars and all realtime bars.
plot(close, "Close", linewidth = 2)
```
