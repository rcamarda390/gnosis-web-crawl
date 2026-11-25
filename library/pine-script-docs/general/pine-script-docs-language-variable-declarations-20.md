---
title: "Variable declarations: Scopes (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Scopes (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-21.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Scopes (cont. 2).

## Scopes (cont. 2)

By contrast, if we move the counter variable declaration above the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure in the previous code, the variable then belongs to the global scope. With this change, the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call can now use the variable. Additionally, the script can still use the identifier in the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure’s [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operation to [reassign](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) the variable without causing an error, because a global variable is accessible to the local scopes of the structures defined after its declaration:

```
//@version=6
indicator("Visibility of outer scopes demo")

//@variable A persistent *global* variable that tracks the number of upward bars.
//          The global scope encloses all parts of the script. Therefore, the `if` structure below can access
//          this variable.
var int counter = 0

if close > open
    // Increment the variable's value by 1 in this scope. This does not cause an error, as `counter` refers to the
    // global variable declared above.
    counter += 1

// Plot the global `counter` series.
plot(counter, "Up bar count", color.teal, 3)
```

Note that:
- The script uses the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to enable the counter variable and its value to persist across bars. To learn more about this keyword, see the [Declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section below.

## Scopes (cont. 3)

Each variable in a script is a unique container that stores a specific value or reference (ID). As such, every variable that belongs to the same scope must have a unique identifier, because using two variables with identical names in the same scope causes ambiguity. The only exception is for variables that have a [single underscore](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) (_) as their identifier, because the identifier makes those variables unusable.

However, variables that belong to different scopes can have the same identifier, even if they differ in their [qualified types](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) or [declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), because the identifier refers to only one specific variable while the script executes the scope where each variable declaration occurs.

For example, the script below calculates the percentage difference between the total number of rising and falling bars. It declares three variables named counter for its calculations. The script declares the first two inside the separate [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structures, and the last one below those structures in the global scope. Although multiple variables share the counter identifier, each exists in a different scope, and the identifier refers to only one of those variables at a time. Therefore, the script compiles successfully:
