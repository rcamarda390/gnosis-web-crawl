---
title: "User-defined functions: No nested definitions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: No nested definitions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-24.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: No nested definitions.

## No nested definitions

The body of a user-defined function cannot contain the definition of another user-defined function. Likewise, [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) and [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) cannot include function definitions in their local blocks. Function and [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) definitions are allowed only in the script’s global scope.

For example, the following f() function definition causes a compilation error, because it attempts to define another function, g(), within its body:

```
//@version=6
indicator("Invalid nested definition demo")

f(x, y) =>
    // Defining a separate function inside the body of `f()` is not allowed.
    g(a, b) => math.sqrt(a * a + b * b)
    g(x, y) / (x + y)

plot(f(open, close))
```

Instead of attempting to define g() within the scope of f(), we can move the definition of g() above f() in the global scope:

```
//@version=6
indicator("Moving nested definitions to the global scope demo")

// If we move `g()` to the global scope, above `f()`, the `f()` function can use it, and no error occurs.
g(a, b) => math.sqrt(a * a + b * b)

f(x, y) =>
    g(x, y) / (x + y)

plot(f(open, close))
```

## No recursive functions

In contrast to functions in some programming languages, user-defined functions in Pine Script cannot contain calls to themselves within their bodies. Instead of using recursive function structures, programmers can replace those structures with equivalent [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) calculations.

For instance, the following gcd() function causes a compilation error because it includes a gcd() call within its body:

```
//@version=6
indicator("Invalid recursive function demo")

gcd(int x, int y) =>
    // This expression causes an error. `gcd()` cannot call itself.
    y == 0 ? x : gcd(y, x % y)

plot(gcd(15, 20))
```

Instead of attempting to use recursion, we can reformat the function’s structure to perform the necessary calculations using iteration. The example version below achieves our intended calculations using a [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop and no recursive gcd() calls:

```
//@version=6
indicator("Replacing recursion with loops demo")

// This function performs the same intended calculations as the invalid recursive structure.
// It uses separate local variables to track values, and modifies those variables in a `while` loop
// until it finds the greatest common divisor for two positive integers.
gcd(int x, int y) =>
    int a = x
    int b = y
    while b != 0
        int remainder = a % b
        a := b
        b := remainder
    a

plot(gcd(15, 20))
```

[

Previous

#### Built-ins](/pine-script-docs/language/built-ins)[

Next

#### Objects](/pine-script-docs/language/objects)

## On this page[

- Introduction](#introduction)[
- Structure and syntax](#structure-and-syntax)[
- Single-line functions](#single-line-functions)[
- Multiline functions](#multiline-functions)[
- Functions that return multiple results](#functions-that-return-multiple-results)[
- Declaring parameter types](#declaring-parameter-types)[
- Type keywords](#type-keywords)[
- Qualifier keywords](#qualifier-keywords)[
- Documenting functions](#documenting-functions)[
- Function scopes](#function-scopes)[
- Scope of a function call](#scope-of-a-function-call)[
- Function overloading](#function-overloading)[
- Limitations](#limitations)[
- No global-only built-in function calls](#no-global-only-built-in-function-calls)[
- Consistent types for each call](#consistent-types-for-each-call)[
- Cannot modify global variables or parameters](#cannot-modify-global-variables-or-parameters)[
- No nested definitions](#no-nested-definitions)[
- No recursive functions](#no-recursive-functions)
