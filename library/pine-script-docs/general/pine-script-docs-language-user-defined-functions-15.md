---
title: "User-defined functions: Documenting functions (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Documenting functions (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-16.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Documenting functions (cont. 4).

## Documenting functions (cont. 4)

```
//@function         Calculates an EMA of a source series with a specified `length`, and then
//                  computes a mixture between the EMA and the original value based on the `mix` value.
//
//                  (**New text line**) For consistency, calls to this function should execute on every bar.
mixEMA(float source, int length, float mix = 1.0) =>
    // Raise an error if the `mix` value is out of the supported range.
    if mix < 0 or mix > 1
        runtime.error("The `mix` value must be a number between 0 and 1.")

    // Calculate the EMA of `source`.
    float ma = ta.ema(source, length)
    // Mix the `source` and `ma` values and return the result.
    float result = (1.0 - mix) * source + mix * ma
```

Annotations support a limited range of [Markdown](https://en.wikipedia.org/wiki/Markdown#Examples) syntax, which enables custom text formats in the Pine Editor’s pop-up window. The example below shows some of the syntax that the window can render. To view the annotation’s results, copy the code and hover over the f identifier inside the Pine Editor:

```
//@function This annotation shows some common Markdown syntax that the Pine Editor can render in its pop-up window.
//
// ---
//
// `Monospace with gray background`
//
// *Italic text*
//
// **Bold text**
//
// ***Bold and italic***
//
// ~Strikethrough~
//
// ---
//
// > Block quotation
//
// ---
//
// Bulleted list:
// - Item 1
// - Item 2
//
// ---
//
// Numbered list:
// 1. Item 1
// 1. Item 2
//
// ---
//
// ```
// // Code block format
// float x = 1.5
// ```
//
// ---
//
// Hyperlink:
//
// The [@function](https://www.tradingview.com/pine-script-reference/v6/#an_@function) annotation is very flexible.
//
// ---
//
// # Heading 1
// ## Heading 2
// ### Heading 3
//
// ---
f() => int(na)
```

## Documenting functions (cont. 5)

NoteThe annotation syntax in the above example affects only the appearance of text displayed by the Pine Editor’s autosuggest feature; it does not affect text formatting in script publications. See the [Title and description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) section of the [Publishing scripts](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) page to learn the formatting syntax for publication descriptions.

## Function scopes

All variables, expressions, and statements have a designated [scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md), which refers to the part of the script where they are defined and accessible. Every script has one global scope and zero or more local scopes.

Each function definition creates a distinct local scope. All code written in the function’s header and body belongs exclusively to that definition; no code outside the function can access its declared variables or parameters.

For example, the following script defines a function named myFun(). The function’s body contains a variable named result. The script attempts to use a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call, in the global scope, to display the value of that variable. This script causes a compilation error, because the global scope cannot access the function’s local identifiers, and there is no global variable named result:

```
//@version=6
indicator("Inaccessible scope demo")

//@function Multiplies `x` by a pseudorandom value and returns the result.
myFun(float x = 10) =>
    // This variable belongs to the function definition; other scopes cannot access it.
    float result = math.random() * x

// This `plot()` call causes a compilation error. There is no *global* `result` variable available for plotting.
plot(result)
```
