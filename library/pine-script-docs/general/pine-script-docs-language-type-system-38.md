---
title: "Type system: Modifying variables vs. objects (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Modifying variables vs. objects (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-37.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-39.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Modifying variables vs. objects (cont. 1).

## Modifying variables vs. objects (cont. 1)

```
//@version=6
indicator("Reassigning reference-type variables demo")

if barstate.islastconfirmedhistory
    // Create a new `label` object and assign its reference to `myLabel`.
    label myLabel = label.new(bar_index, 0, "First label")

    // Create another `label` object and assign that object's reference to the variable.
    // This reassignment operation does not overwrite the first label. It only changes the variable's assigned
    // reference. The first object still exists and produces an output on the chart.
    myLabel := label.new(bar_index, 20, "Second label")
```

Note that:
- Objects remain in memory until a script no longer uses them. For [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), the runtime system automatically maintains a limited number of active objects. It begins deleting those objects, starting with the oldest ones, only if a script reaches its drawing limit (e.g., ~50 labels by default).
- A script can also explicitly delete objects of drawing types by using the built-in *.delete() functions, such as [label.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.delete). For example, if we add the call label.delete(myLabel) before the final line in the code above, the script removes the first label before assigning the second label’s reference to the myLabel variable.

## Modifying variables vs. objects (cont. 2)

Because objects are not values, but entities that store data separately, scripts do not modify their data by reassigning the variables that reference them. To access or modify an object’s data, programmers must do either of the following, depending on the type:
- Use the built-in getter and setter functions available for most special types. For example, [label.get_x()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.get_x) retrieves the x value from a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) object, and [label.set_x()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_x) updates a label’s x value.
- Use dot notation syntax on a variable of a [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or the [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) type to access the object’s field. Then, to change the field’s assigned data, use a reassignment or compound assignment operator after the syntax. For example, myObj.price retrieves the price field of the object referenced by the myObj variable, and myObj.price := 10 sets that field’s value to 10.

NoteBecause reference types always inherit the “series” qualifier, all data retrieved from an object also inherits the qualifier. Values stored by an object never qualify as “simple”, “input”, or “const”, even if the script constructs the object using values with those weaker [qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
