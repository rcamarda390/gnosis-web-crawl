---
title: "Type system: Copies vs. shared references"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Copies vs. shared references."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-41.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-43.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Copies vs. shared references.

## Copies vs. shared references

Variables of value types hold values that act as independent copies, because the only way to modify their data is through reassignment. If a script directly assigns one variable’s value to another variable, it can change either variable’s data later without affecting the other variable’s data in any way.

For example, the following script initializes a myVar1 variable with a value of 10, and then initializes a myVar2 variable using myVar1. Afterward, the script adds 10 to myVar1 with the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator, and plots the values of both variables on the chart. The script plots two different values (20 and 10), because changes to the value of myVar1 do not affect the data accessed by myVar2:

```
//@version=6
indicator("Value type independence demo")

// Initialize the first variable with a value of 10.
int myVar1 = 10
// Initialize the second variable using the first. This variable's value is now 10.
int myVar2 = myVar1

// Increase the first variable's value by 10. Now, the value of `myVar1` is 20, but the value of `myVar2` is still 10.
myVar1 += 10

// Plot both values for comparison.
plot(myVar1, "First variable", color.blue, 3)
plot(myVar2, "Second variable", color.purple, 3)
```

The same behavior does not apply to variables of reference types. Assigning the reference stored by one variable to another does not create a new copy of an object. Instead, both variables refer to the same object in memory. As a result, the script can access or change that object’s data through either variable and produce the same results.

## Copies vs. shared references (cont. 1)

The following example demonstrates this behavior. On the last historical bar, the script creates a new label with [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) and assigns the returned reference to the myLabel1 variable. Then, it initializes the myLabel2 variable using myLabel1. The script calls [label.set_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_color) to modify the label referenced by myLabel1, and then calls [label.set_style()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_style) and [label.set_text()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_text) to modify the one referenced by myLabel2.

A newcomer to reference types might expect this script to display two separate labels, with different colors, orientation, and text. However, the script shows only one label on the chart, and that label includes the changes from all label.set_*() calls. Modifying the label referenced by myLabel2 directly affects the one referenced by myLabel1, and vice versa, because both variables refer to the same [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) object:
