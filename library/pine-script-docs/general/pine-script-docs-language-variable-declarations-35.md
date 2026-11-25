---
title: "Variable declarations: ​varip​ (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​varip​ (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-36.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​varip​ (cont. 6).

## ​varip​ (cont. 6)

For example, the script below uses [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) to declare a variable named testPoint that stores a persistent reference to a [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) object. Then, it uses the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator to increase the value of the object’s price field by one on each execution and plots the field’s final value for each bar. The plot increments by one across all historical bars, where the script executes only once per bar. On realtime bars, the plot increments by the number of ticks available for each bar, because the chart point’s price field does not reset to a previous state after each [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operation while a bar is open:

```
//@version=6
indicator("Persistent built-in object demo")

//@variable Stores a persistent reference to a `chart.point` object. The object's fields persist across ticks.
varip chart.point testPoint = chart.point.now(0)

// Increment the `price` field of the persistent chart point.
testPoint.price += 1

// Plot the field's value on the chart.
plot(testPoint.price, "Persistent `price` field value", linewidth = 3)
// Highlight the background of realtime bars for visual reference.
bgcolor(barstate.isrealtime ? color.new(color.orange, 80) : na, title = "Realtime bar highlight")
```

## ​varip​ (cont. 7)

Note that:
- The same persistent behavior applies to built-in objects whose IDs are stored in collections referenced by [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables. For example, if a script declares a [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variable that references an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) of [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) IDs, changes to the chart points referenced by the array, and their fields, persist across ticks.

NoteIn contrast to objects of built-in reference types, objects of [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) do not automatically apply [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) behaviors to their fields when referenced by variables declared using the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword. To enable these behaviors for the fields of a UDT, prefix the identifier of each field with the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword in the UDT declaration. See the [Objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) page for an example.
