---
title: "Methods: Method overloading"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/methods
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Methods: Method overloading."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-methods.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-methods-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-methods-6.md
---

# Methods

> Source: https://www.tradingview.com/pine-script-docs/language/methods · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Methods: Method overloading.

## Method overloading

User-defined methods can override and overload existing built-in and user-defined methods with the same identifier. This capability allows users to define multiple routines associated with different parameter signatures under the same method name.

As a simple example, suppose we want to define a method to identify a variable's type. Since we must explicitly specify the type of object associated with a user-defined method, we will need to define overloads for each type that we want it to recognize.

Below, we have defined a getType() method that returns a string representation of a variable's type with overloads for the five primitive types:

```
// @function   Identifies an object's type.
// @param this Object to inspect.
// @returns    (string) A string representation of the type.
method getType(int this) =>
    na(this) ? "int(na)" : "int"

method getType(float this) =>
    na(this) ? "float(na)" : "float"

method getType(bool this) =>
    // "bool" values only have two states, `true` and `false`, but never `na`.
    "bool"

method getType(color this) =>
    na(this) ? "color(na)" : "color"

method getType(string this) =>
    na(this) ? "string(na)" : "string"
```

Now we can use these overloads to inspect some variables. This script uses [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) to format the results from calling the getType() method on five different variables into a single results string, then displays the string in the lbl label using the built-in [set_text()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_text) method:

## Method overloading (cont. 1)

```
//@version=6
indicator("Type Inspection")

// @function   Identifies an object's type.
// @param this Object to inspect.
// @returns    (string) A string representation of the type.
method getType(int this) =>
    na(this) ? "int(na)" : "int"

method getType(float this) =>
    na(this) ? "float(na)" : "float"

method getType(bool this) =>
    na(this) ? "bool(na)" : "bool"

method getType(color this) =>
    na(this) ? "color(na)" : "color"

method getType(string this) =>
    na(this) ? "string(na)" : "string"

a = 1
b = 1.0
c = true
d = color.white
e = "1"

// Inspect variables and format results.
results = str.format(
 "a: {0}\nb: {1}\nc: {2}\nd: {3}\ne: {4}",
 a.getType(), b.getType(), c.getType(), d.getType(), e.getType()
 )

var label lbl = label.new(0, 0)
lbl.set_x(bar_index)
lbl.set_text(results)
```

Note that:
- The underlying type of each variable determines which overload of getType() the compiler will use.
- The method will append “(na)” to the output string when a variable is na to demarcate that it is empty.
