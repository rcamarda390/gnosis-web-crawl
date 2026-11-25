---
title: "Variable declarations: Single-variable declarations (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Single-variable declarations (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-6.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Single-variable declarations (cont. 5).

## Single-variable declarations (cont. 5)

Note that:
- The [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword specifies that the script cannot [reassign](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) the variable. For [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) such as “string”, it also declares that the variable’s [qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) is “const”, meaning that it accepts only constant values that are available at compile time.
- The script uses the [int](https://www.tradingview.com/pine-script-reference/v6/#type_int), [float](https://www.tradingview.com/pine-script-reference/v6/#type_float), [bool](https://www.tradingview.com/pine-script-reference/v6/#type_bool), [color](https://www.tradingview.com/pine-script-reference/v6/#type_color), and [string](https://www.tradingview.com/pine-script-reference/v6/#type_string) keywords to specify the [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of each variable. Using type keywords is optional in all the above declarations, because the compiler can automatically determine the appropriate types, but doing so helps promote readability. See the [Declaring qualified types](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section to learn more about type and qualifier keywords.
- The script can assign the result of the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure to a variable because both of the structure’s local blocks return the same type (“color”). See the [Matching local block type requirement](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) section of the [Conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) page to learn more.

## Single-variable declarations (cont. 6)

It’s important to note that a script cannot use a custom variable in any expressions or statements that precede the variable’s declaration, because the variable is not available at that point in the code. Attempting to use a variable in any code before its declaration causes a compilation error.

For example, moving the median declaration in the previous script to the end of the source code causes an error, because the script can no longer access the variable for the isUptrend calculation or the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call:

```
//@version=6
indicator("Inaccessible variable demo", overlay = true)

const string PLOT_TITLE = "Median"

int lengthInput = input.int(20, "Length", 1)

bool isUptrend = ta.valuewhen(median != median[1], median > median[1], 0)

color plotColor = if isUptrend
    color.green
else
    color.red

plot(series = median, title = PLOT_TITLE, color = plotColor, linewidth = 3)

// Moving this statement to the bottom of the code makes `median` *inaccessible* to all code above.
// This change causes an error, because `isUptrend` and the `plot()` call both require the variable's value.
float median = ta.median(hl2, length = lengthInput)
```

NoteThe [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop structure uses a single-variable declaration in its header to declare a local counter variable. Likewise, the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) structure can declare a single local variable in its header to store items from a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). These types of declarations use a different syntax than that of the declarations described above. See the [Loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) page to learn more.
