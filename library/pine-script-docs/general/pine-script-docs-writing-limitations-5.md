---
title: "Limitations: Line, box, polyline, and label limits (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/limitations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Limitations: Line, box, polyline, and label limits (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-6.md
---

# Limitations

> Source: https://www.tradingview.com/pine-script-docs/writing/limitations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Limitations: Line, box, polyline, and label limits (cont. 2).

## Line, box, polyline, and label limits (cont. 2)

```
//@version=6

// Approximate maximum number of label drawings
MAX_LABELS = 10

indicator("conditional labels", overlay = false, max_labels_count = MAX_LABELS)

// Add background color for the last MAX_LABELS bars.
bgcolor(bar_index > last_bar_index - MAX_LABELS ? color.new(color.green, 80) : na)

longCondition =  bar_index % 2 != 0
shortCondition = bar_index % 2 == 0

// Add a "Buy" label when `longCondition` is true.
if longCondition
    label.new(bar_index,  0, text = "Buy", color = color.new(color.green, 0), style = label.style_label_up)
// Add a "Sell" label when `shortCondition` is true.
if shortCondition
    label.new(bar_index, 0, text = "Sell", color = color.new(color.red, 0), style = label.style_label_down)

plot(longCondition  ? 1 : 0)
plot(shortCondition ? 1 : 0)
```

## Table limits

Scripts can display a maximum of nine [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) on the chart, one for each of the possible locations: [position.bottom_center](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dbottom_center), [position.bottom_left](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dbottom_left), [position.bottom_right](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dbottom_right), [position.middle_center](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dmiddle_center), [position.middle_left](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dmiddle_left), [position.middle_right](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dmiddle_right), [position.top_center](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dtop_center), [position.top_left](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dtop_left), and [position.top_right](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dtop_right). When attempting to place two tables in the same location, only the newest instance will show on the chart.

## Number of calls

A script can use up to 40 unique calls to the functions in the request.*() namespace, or up to 64 unique calls if the user has the [Ultimate plan](https://www.tradingview.com/pricing/). A subsequent call to the same request.*() function with the same arguments is not typically unique. This limitation applies when using any of the following request.*() functions:
- [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security)
- [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf)
- [request.currency_rate()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.currency_rate)
- [request.dividends()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.dividends)
- [request.splits()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.splits)
- [request.earnings()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.earnings)
- [request.quandl()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.quandl)
- [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial)
- [request.economic()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.economic)
- [request.seed()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.seed)

NoteThe [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function has unique limitations. A script can execute only one unique call to this function. Additionally, only users who have a [Premium or Ultimate plan](https://www.tradingview.com/pricing/) can use scripts that call it. To learn more about this function and how to use it, refer to the [​request.footprint()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page.
