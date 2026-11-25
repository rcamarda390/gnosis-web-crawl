---
title: "Variable declarations: Scopes (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Scopes (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-22.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Scopes (cont. 4).

## Scopes (cont. 4)

```
//@version=6
indicator("Identical variable names in different scopes demo")

//@variable Stores the total number of up bars if `close > open`, and `na` otherwise.
int risingCount = if close > close[1]
    // Declare a local variable named `counter` and increment its value.
    // This variable is a unique entity that exists only in this `if` structure's scope. No other scopes can access it.
    var int counter = 0
    counter += 1 // Modifies the variable declared on line 8.

//@variable Stores the total number of down bars if `close < open`, and `na` otherwise.
int fallingCount = if close < close[1]
    // Declare another variable named `counter` and increment its value.
    // Although it has the same name as the variable in the `if` block above, it exists only in this structure's scope.
    var int counter = 0
    counter += 1 // Modifies the variable declared on line 15. Does not affect the variable on line 8.

// Declare a global variable named `counter` and increment its value. The identifier here does not refer to either of
// the local variables above, because this declaration is in the outermost scope.
var int counter = 0
counter += 1 // Modifies the variable declared on line 20. Does not affect the ones on lines 8 and 15.

//@variable The percentage difference between the total number of up bars and down bars.
//          The `counter` identifier in the expression refers to the variable declared on line 20.
float diff = 100 * (fixnan(risingCount) - fixnan(fallingCount)) / counter

// Plot the `diff` series as a color-coded line.
plot(diff, "Up bars - down bars %", diff > 0 ? color.teal : color.maroon, 3)
```

## Scopes (cont. 5)

Note that:
- The script declares the global risingCount and fallingCount variables to store the values returned by the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structures, because the local counter variables are not accessible to the expressions outside their local scopes. When either structure executes its scope, it returns the result of its counter += 1 statement. Otherwise, it returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
- If we move the variable declaration on line 20 in this script above the two [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statements, a compiler warning occurs because the local variables named counter shadow the global variable. See the [Shadowing](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section below to learn more.
