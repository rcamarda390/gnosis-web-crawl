---
title: "Type system: Modifying variables vs. objects (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Modifying variables vs. objects (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-38.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-40.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Modifying variables vs. objects (cont. 3).

## Modifying variables vs. objects (cont. 3)

The example below creates a [chart point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) instance on the first bar, and then modifies the two objects on every bar. With each execution, the script updates the price (“float”) and index (“int”) fields of the chart point, then uses its reference in a [label.set_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_point) call to change the label’s coordinates. Lastly, the script uses [label.get_y()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.get_y) to get the label’s y value (“float”), then uses a plot to display the value:

```
//@version=6
indicator("Modifying objects demo", overlay = true)

//@variable Maintains a persistent reference to one `chart.point` object with an initial `price` field of `na`.
var chart.point myPoint = chart.point.now(na)

//@variable Maintains a persistent reference to one `label` object initialized using the `myPoint` chart point.
var label myLabel = label.new(myPoint, "Persistent label")

// Update the chart point referenced by `myPoint` on each bar by reassigning the object's *fields*.
myPoint.index := bar_index
myPoint.price := close

// Update the label referenced by `myLabel` using a call to `label.set_point()`. The call uses the `index` field of
// the chart point for the label's x-coordinate, and the `price` field for the y-coordinate.
label.set_point(myLabel, myPoint)

// Retrieve the y-coordinate from the `myLabel` label, confirming that both persistent objects were modified.
plot(label.get_y(myLabel), "Label y-coordinate")
```

## Modifying variables vs. objects (cont. 4)

Note that:
- The [label.set_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_point) call in this example uses the index field of the chart point to set the label’s x value, and it uses the price field to set the y value. It does not use the time field from the chart point for the x value, because the default xloc property for labels is [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_index).

#### Modifying global data in local scopes

Every script has one global [scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md), and it includes zero or more local scopes from any [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), or other structures. Most structures that create local scopes can access and use any global variables declared above them in the source code, because a script’s local scopes embed into the global scope.

Conditional structures and loops defined in the global scope, as well as the nested structures within them, can also contain [reassignment](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or [compound assignment](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) operations that modify global variables. In other words, either of these structures can directly change the data associated with global variables of value types and reference types.
