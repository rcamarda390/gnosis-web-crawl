---
title: "Variable declarations: Introduction (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Introduction (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-3.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Introduction (cont. 2).

## Introduction (cont. 2)

```
// Declares a variable named `oc2` that holds a "series float" value.
oc2 = (open + close) / 2

// Declares a variable named `MULT` that holds a "const float" value.
// The `const` and `float` keywords are optional. Using `const` prevents the script from changing the value later.
const float MULT = 2.5

// Declares *three* variables named `basis`, `upper`, and `lower` to hold all the values returned by `ta.bb()`.
// This declaration format does not support keywords; each variable inherits the type of its assigned value.
[basis, upper, lower] = ta.bb(oc2, 20, MULT)

// Declares a variable named `ratio`. The type is "series float".
// The `float` keyword is optional, but helps promote readability.
float ratio = math.pow((oc2 - basis) / (upper - lower), 3)

// Declares a `ratioColor` variable to hold a "series color" value returned by a `switch` structure.
// The `series` and `color` keywords are optional.
series color ratioColor = switch
    ratio >  0.05 => color.green
    ratio < -0.05 => color.red
    => color.gray

// Declares a variable named `historyBarsStr` on the *first* bar only. Its type is "series string".
// The `var` keyword causes the variable and its value to *persist* across subsequent bars.
var historyBarsStr = "Historical bars: " + str.tostring(last_bar_index + 1)

// Declares a persistent `timeLabel` variable to hold a `label` ID. The `label` keyword is optional.
var label timeLabel = label.new(
    last_bar_time, 0, historyBarsStr, xloc.bar_time, yloc.price, color.blue, label.style_label_left
)

// Declares a persistent "float" variable named `highLevel`.
// The `float` keyword is *required* because the initial value is *undefined*.
// The `varip` keyword causes the variable to persist across *every* execution, not just every bar.
varip float highLevel = na

// These statements declare variables to hold "plot" IDs, which the script can use in `fill()` function calls.
ratioPlot = plot(ratio, "Ratio", ratioColor, 3)
basisPlot = plot(0, "Zero")
```

## Introduction (cont. 3)

Regardless of format, several key characteristics and limitations apply to user-defined variables:
- Every variable has one qualified type, even if its declaration does not explicitly [specify the type](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) in the code. Variables declared without [type keywords](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) or [qualifier keywords](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) inherit type information from their assigned data. A variable’s qualified type never changes across script executions.
- Most custom variables are mutable. Scripts can [reassign](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) mutable variables by using the [reassignment](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or [compound assignment](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) operators. However, they cannot reassign any global variables from inside [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md).
- The [scope](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) of a variable depends on the location of its declaration in the code. The scope determines which parts of the script can access that variable. A variable is available to all parts of a script after its declaration in the same scope or a nested scope, but not to any part that is before the declaration or in an outer scope.
- Variables in different scopes can have the same name, but all variables in the same scope require unique names. The only exception is for variables whose identifier is an [underscore](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) (_), which makes them unusable in any expressions or statements.
