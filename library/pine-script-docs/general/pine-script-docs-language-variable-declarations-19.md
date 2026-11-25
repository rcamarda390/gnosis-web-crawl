---
title: "Variable declarations: Scopes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Scopes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-20.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Scopes.

## Scopes

The scope of a variable refers to the region of a script in which the script can use the declared [identifier](by-subject/pine-script-docs/general/pine-script-docs-language-identifiers.md) to access that variable and its data. Every script has one global scope and zero or more local scopes.

The location of a variable declaration in a source code determines the resulting variable’s scope:
- A variable declared inside the code block of a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), or a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) definition belongs to a unique local scope.
- All variables declared outside these structures, as signified by non-indented lines of code, belong to the script’s global scope.

The global scope is the outermost scope; it encloses all parts of the script defined in the source code. Every local scope is an inner scope, nested into an outer scope, that encloses only the parts of the script defined within a specific structure. In general, declared variables that belong to a given outer scope are accessible to the inner scopes defined within that scope, but only if the structures that create those scopes are below the variable declarations in the code. However, variables that belong to an inner scope are not accessible to any outer scope.

## Scopes (cont. 1)

For example, the following script declares a variable named counter and increments its assigned value inside the scope of an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure, then attempts to use that local variable’s identifier for the series argument of a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call in the global scope. This script causes a compilation error, because only the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure can use the counter identifier to access the variable declared within it. In the global scope, the identifier does not refer to a valid variable:

```
//@version=6
indicator("Visibility of inner scopes demo")

if close > open
    //@variable A persistent *local* variable that tracks the number of upward bars.
    //          Only the `if` structure's scope can access this variable. The variable is inaccessible to other scopes.
    var int counter = 0
    // Increment the variable's value by 1 in this scope.
    counter += 1

// The use of `counter` in this `plot()` call causes a compilation error.
// No variable with that name exists in this scope, and the outermost (global) scope cannot access local variables.
plot(counter, "Up bar count", color.teal, 3)
```
