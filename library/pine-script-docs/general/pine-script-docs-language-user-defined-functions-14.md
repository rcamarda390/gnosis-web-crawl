---
title: "User-defined functions: Documenting functions (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Documenting functions (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-15.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Documenting functions (cont. 2).

## Documenting functions (cont. 2)

```
//@function         Calculates an EMA of a source series, and mixes it with the `source` value.
//@param source     The series of values to process.
//@param length     The length of the EMA's smoothing parameter.
//@param mix        Optional. The mix ratio. Requires a value from 0 to 1. The default is 1.
//@returns          The mixture between the `source` value and its EMA.
mixEMA(float source, int length, float mix = 1.0) =>
    // Raise an error if the `mix` value is outside the supported range.
    if mix < 0 or mix > 1
        runtime.error("The `mix` value must be a number between 0 and 1.")

    // Calculate the EMA of `source`.
    float ma = ta.ema(source, length)
    // Mix the `source` and `ma` values and return the result.
    float result = (1.0 - mix) * source + mix * ma
```

Note that:
- The pop-up window that shows annotation text automatically removes most leading or repeated whitespaces in its formatted result.

The description attached to any function annotation can occupy more than one comment line in the source code, but only if there are no blank lines between each comment line. For example, the following code block contains //@function and //@param annotations that both define descriptions across three comment lines:

## Documenting functions (cont. 3)

```
//@function         Calculates an EMA of a source series with a specified `length`, and then
//                  computes a mixture between the EMA and the original value based on the `mix` value.
//                  For consistency, calls to this function should execute on every bar.
//@param source     The series of values to process.
//@param length     The length of the EMA's smoothing parameter.
//@param mix        Optional. The mix ratio. Requires a value from 0 to 1. If 0, the result is the `source` value.
//                  If 1, the result is the EMA. If between 0 and 1, the result is a mixture between the two values.
//                  The default is 1.
//@returns          The mixture between the `source` value and its EMA.
mixEMA(float source, int length, float mix = 1.0) =>
    // Raise an error if the `mix` value is out of the supported range.
    if mix < 0 or mix > 1
        runtime.error("The `mix` value must be a number between 0 and 1.")

    // Calculate the EMA of `source`.
    float ma = ta.ema(source, length)
    // Mix the `source` and `ma` values and return the result.
    float result = (1.0 - mix) * source + mix * ma
```

Note that each separate comment line in an annotation block does not typically create a new line of text in the displayed description. Programmers can create annotations with multiline descriptions by adding empty comment lines to the annotation block. For example:
