---
title: "Type system: Using ​const​ with reference types (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Using ​const​ with reference types (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-44.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Using ​const​ with reference types (cont. 2).

## Using ​const​ with reference types (cont. 2)

```
//@version=6
indicator("Invalid reassignment demo")

//@variable Holds a reference to an array of three pseudorandom "float" values.
//          Although the variable is declared using `const`, the reference returned by `array.from()` has the "series"
//          qualifier, because each execution creates a new, unique array object. Additionally, all elements in the
//          array are of the type "series float".
const array<float> randArray = array.from(math.random(), math.random(), math.random())

// This line causes an error, because the `const` keyword prevents reassignment operations on the `randArray` variable.
randArray := array.new<float>(3, 0.0)

// Plot the sum of the `randArray` elements.
plot(randArray.sum())
```

It’s important to note that the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword does not directly prevent a script from modifying a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [drawing object](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) referenced by a variable or function parameter. Scripts can still use the available setter functions to change that object’s data, because those functions do not affect the identifier’s associated reference.

Below, we edited our script by including a call to [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set). The call sets the first element of the array referenced by randArray to 0. Although the contents of the array change after each randArray declaration, the variable’s assigned reference does not, so no error occurs:

## Using ​const​ with reference types (cont. 3)

```
//@version=6
indicator("Valid modification demo")

//@variable Holds a reference to an array of three pseudorandom "float" values.
//          Although the variable is declared using `const`, the reference returned by `array.from()` has the "series"
//          qualifier, because each execution creates a new, unique array object. Additionally, all elements in the
//          array are of the type "series float".
const array<float> randArray = array.from(math.random(), math.random(), math.random())

// This line *does not* cause an error, even though it changes the array's contents, because `randArray` still refers
// to the *same* array instance for the rest of the execution.
array.set(randArray, 0, 0.0)

// Plot the sum of the `randArray` elements.
plot(randArray.sum())
```

[

Previous

#### Execution model](/pine-script-docs/language/execution-model)[

Next

#### Script structure](/pine-script-docs/language/script-structure)

## On this page[

- Introduction](#introduction)[
- Qualifiers](#qualifiers)[
- const](#const)[
- input](#input)[
- simple](#simple)[
- series](#series)[
- Types](#types)[
- Value types](#value-types)[
- int](#int)[
- float](#float)[
- bool](#bool)[
- color](#color)[
- string](#string)[
- Enum types](#enum-types)[
- Reference types](#reference-types)[
- plot and hline](#plot-and-hline)[
- Drawing types](#drawing-types)[
- Chart points](#chart-points)[
- footprint and volume_row](#footprint-and-volume_row)[
- Collections](#collections)[
- User-defined types](#user-defined-types)[
- void](#void)[
- na value](#na-value)[
- Type casting](#type-casting)[
- Tuples](#tuples)[
- Value vs. reference types](#value-vs-reference-types)[
- Modifying variables vs. objects](#modifying-variables-vs-objects)[
- Modifying global data in local scopes](#modifying-global-data-in-local-scopes)[
- Copies vs. shared references](#copies-vs-shared-references)[
- Using const with reference types](#using-const-with-reference-types)
