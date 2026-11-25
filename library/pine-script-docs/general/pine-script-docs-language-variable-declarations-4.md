---
title: "Variable declarations: Single-variable declarations (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Single-variable declarations (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-5.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Single-variable declarations (cont. 2).

## Single-variable declarations (cont. 2)

- [=](https://www.tradingview.com/pine-script-reference/v6/#op_=) is the [assignment operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). The expression or structure part to the right of the operator determines the initial value or reference that it assigns to the new variable. expression refers to a literal value, the identifier of another variable, an operation, or a function or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) call that returns a single value or reference. structure refers to any [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) or [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) that returns a single value or reference.

The example below demonstrates a single-variable declaration that declares a “float” variable named median to hold the current value returned by a [ta.median()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.median) function call:

```
//@variable  Holds the 20-bar median of `hl2` values as of the current bar.
float median = ta.median(hl2, 20)
```

Note that:
- This statement initializes the median variable anew on every execution, because it does not specify a different [declaration mode](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) with the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword. Each execution thus updates the variable with the function call’s latest result for the current bar.
- The //@variable comment is an optional [annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) that documents the declared variable in the code. Users can hover over the median identifier in the Pine Editor to view a pop-up window that displays the specified line of text.

## Single-variable declarations (cont. 3)

After a script declares a variable, it can then use that variable in any subsequent part of the code in the same [scope](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) or a nested scope. The variable’s identifier serves as a placeholder for a specific value or reference in the script’s logic. When the script evaluates an expression that contains the identifier, it retrieves the variable’s saved data and uses that data in the calculation.

For example, the following script calculates the median of [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2) values over a specified number of bars, then plots the median on the chart as a color-coded line. It declares variables to store the median and other values for the calculations, and uses three of the variables as arguments for the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call at the end:

## Single-variable declarations (cont. 4)

```
//@version=6
indicator("Single-variable declarations demo", overlay = true)

//@variable Holds a "const string" value for use as the `title` argument in the `plot()` call.
const string PLOT_TITLE = "Median"

//@variable Holds an "input int" value for use as the `length` argument in the `ta.median()` call.
int lengthInput = input.int(20, "Length", 1)

//@variable Stores the current median of `hl2` values over `lengthInput` bars. The value updates on every bar.
//          The script uses it to calculate `isUptrend`, and to define the `series` argument of the `plot()` call.
float median = ta.median(hl2, length = lengthInput)

//@variable Holds `true` if the last change in the `median` value was positive, and `false` otherwise.
bool isUptrend = ta.valuewhen(median != median[1], median > median[1], 0)

//@variable Holds the value of `color.green` if the value of `isUptrend` is `true`, and `color.red` otherwise.
color plotColor = if isUptrend
    color.green
else
    color.red

// Plot the current `median` value. Set the plot's title and color using the values of `PLOT_TITLE` and `plotColor`.
plot(series = median, title = PLOT_TITLE, color = plotColor, linewidth = 3)
```
