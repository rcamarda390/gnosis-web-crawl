---
title: "Inputs: Input function parameters (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Input function parameters (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-5.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Input function parameters (cont. 3).

## Input function parameters (cont. 3)

The minimum valid value for the input field in an [integer input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) or [float input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md).

maxval

The maximum valid value for the input field in an [integer input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) or [float input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md).

step

The increment by which the field’s value changes when clicking the up/down arrows in an [integer input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) or [float input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) widget. The default step value is 1.

confirm

If true, the input widget appears in a “Confirm inputs” dialog box when users add the script to the chart, prompting them to configure the input value before the script executes. By default, this parameter’s value is false. If more than one input.*() call uses confirm = true in the same script, multiple input widgets appear in the dialog box.

Using confirm = true for a [time input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) or [price input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) enables an interactive input mode where users can click on the chart to set time and price values.

The minval, maxval, and step parameters are only present in the second signatures of the [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) and [input.float()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.float) functions. Their first signatures use the options parameter instead. Function calls that use a minval, maxval, or step argument cannot also use an options argument.

## Input types

The next sections explain what each input function does. As we proceed, we will explore the different ways you can use input functions and organize their display.

## Generic input

[input()](https://www.tradingview.com/pine-script-reference/v6/#fun_input) is a simple, generic function that supports the fundamental Pine Script types: “int”, “float”, “bool”, “color” and “string”. It also supports “source” inputs, which are price-related values such as [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [hl2](https://www.tradingview.com/pine-script-reference/v6/#hl2), [hlc3](https://www.tradingview.com/pine-script-reference/v6/#var_hlc3), and [hlcc4](https://www.tradingview.com/pine-script-reference/v6/#var_hlcc4), or which can be used to receive the output value of another script.

Its signature is:

```

input(defval, title, tooltip, inline, group, display, active) → input int/float/bool/color/string | series float
```

The function automatically detects the type of input by analyzing the type of the defval argument used in the function call. This script shows all the supported types and the qualified type returned by the function when used with defval arguments of different types:

```
//@version=6
indicator("`input()`", "", true)
a = input(1, "input int")
b = input(1.0, "input float")
c = input(true, "input bool")
d = input(color.orange, "input color")
e = input("1", "input string")
f = input(close, "series float")
plot(na)
```
