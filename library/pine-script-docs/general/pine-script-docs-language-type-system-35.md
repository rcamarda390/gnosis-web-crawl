---
title: "Type system: Tuples (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Tuples (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-36.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Tuples (cont. 3).

## Tuples (cont. 3)

Conditional structures and loops can use tuples as their return expressions, enabling them to return multiple values at once after the script exits their scopes. For example, the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement below returns a two-item tuple from one of its local blocks:

```
[v1, v2] = if close > open
    [high, close]
else
    [close, low]
```

The following [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statement is equivalent to the above [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement:

```
[v1, v2] = switch
    close > open => [high, close]
    =>              [close, low]
```

It’s crucial to emphasize that only the local scopes of functions, conditional structures, or loops can return tuples. In contrast to [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) and [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statements, [ternary operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) are not conditional structures; they are expressions that do not create local scopes. Therefore, they cannot return tuples.

For example, this line of code attempts to return a tuple from a ternary operation, causing a compilation error:

```
// Causes an error. Only local scopes can return tuples, and the `?:` operator does not create new scopes.
[v1, v2] = close > open ? [high, close] : [close, low]
```

Although all items in a tuple do not have to be of the same type, it’s important to note that every item inherits the same [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). All items within a tuple returned by a local scope inherit either the “simple” or “series” qualifier, depending on the structure and the items’ types. Therefore, because “series” is the stronger qualifier, all other items in the returned tuple automatically inherit the “series” qualifier if at least one item is qualified as “series”.

## Tuples (cont. 4)

For example, the script below defines a getParameters() function that returns a two-item tuple. The script attempts to use the values returned by the function as arguments in a [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) function call, causing a compilation error. The [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) function requires a length argument of the type “simple int”, but the len variable’s type is “series int”. The value assigned to len automatically inherits the “series” qualifier because the source argument of the getParameters() call is of the type “series float”:

```
//@version=6
indicator("Qualified types in tuples demo")

getParameters(float source, simple int length) =>
    // Although the expected type of the `length` parameter is "simple int", the
    // `length` value in the returned tuple inherits the "series" qualifier if the
    // `source` value has that qualifier, because all items in a tuple inherit the *same* qualifier.
    [source, length]

// Declare a tuple containing the values returned by a `getParameters()` call.
// Both variables in this tuple have the "series" qualifier, because `close` is of the type "series float".
[src, len] = getParameters(source = close, length = 20)

// This line causes an error. `ta.ema()` expects a "simple int" `length` argument, but `len` has the type "series int".
plot(ta.ema(source = src, length = len))
```
