---
title: "Inputs: Input functions (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Input functions (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-3.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Input functions (cont. 1).

## Input functions (cont. 1)

Input functions typically contain several parameters that allow programmers to define their default values, value limits, their organization in the “Inputs” tab, and other properties.

Since an input.*() call is simply another function call in Pine Script, programmers can combine them with [arithmetic](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md), [comparison](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md), [logical](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md), and [ternary](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) operators to assign expressions to variables. This simple script compares the result from a call to [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) to the “On” string and assigns the result to the plotDisplayInput variable. This variable is of the “input bool” type because the [==](https://www.tradingview.com/pine-script-reference/v6/#op_==) operator returns a “bool” value:

```
//@version=6
indicator("Input in an expression`", "", true)
bool plotDisplayInput = input.string("On", "Plot Display", options = ["On", "Off"]) == "On"
plot(plotDisplayInput ? close : na)
```

All values returned by input.*() functions except “source” ones are “input” qualified values. See our User Manual's section on [type qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) for more information.

## Input function parameters

The parameters common to all input functions are: defval, title, tooltip, inline, group, display, and active. Some input functions also include other parameters: options, minval, maxval, step and confirm.

Most input parameters require “const” arguments. However, two parameters allow values with stronger [qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md): the active parameter of all input*() functions accepts an “input bool” value, and the defval parameter of [input.source()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.source) accepts a “series float” value.

The parameters that require “const” arguments cannot use dynamic values or results from other input*() calls as arguments, because “input” and other qualifiers are stronger than the “const” qualifier. See the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page for more information.

Let’s examine each parameter:

defval

The default value assigned to the input variable, and the initial value that appears in the input widget. It is the first parameter of all input*() functions. The required type for a defval argument depends on the input function type, e.g., an “int” defval argument for [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int), a “string” defval argument for [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string), etc. The [generic input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) function infers its input type based on the defval argument used in the [input()](https://www.tradingview.com/pine-script-reference/v6/#fun_input) call.

title

The input field’s label in the “Inputs” tab. If the function call does not specify a title string, the input variable’s name appears as the label.

tooltip
