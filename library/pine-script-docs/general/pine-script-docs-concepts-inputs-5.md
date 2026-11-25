---
title: "Inputs: Integer input"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Integer input."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-6.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Integer input.

## Integer input

Two signatures exist for the [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) function; one when options is not used, the other when it is:

```

input.int(defval, title, minval, maxval, step, tooltip, inline, group, confirm, display, active) → input int

input.int(defval, title, options, tooltip, inline, group, confirm, display, active) → input int
```

This call uses the options parameter to propose a pre-defined list of lengths for the MA:

```
//@version=6
indicator("MA", "", true)
maLengthInput = input.int(10, options = [3, 5, 7, 10, 14, 20, 50, 100, 200])
ma = ta.sma(close, maLengthInput)
plot(ma)
```

This one uses the minval parameter to limit the length:

```
//@version=6
indicator("MA", "", true)
maLengthInput = input.int(10, minval = 2)
ma = ta.sma(close, maLengthInput)
plot(ma)
```

The version with the options list uses a dropdown menu for its widget. When the options parameter is not used, a simple input widget is used to enter the value:

## Float input

Two signatures exist for the [input.float()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.float) function; one when options is not used, the other when it is:

```

input.float(defval, title, minval, maxval, step, tooltip, inline, group, confirm, display, active) → input int

input.float(defval, title, options, tooltip, inline, group, confirm, display, active) → input int
```

Here, we use a “float” input for the factor used to multiple the standard deviation, to calculate Bollinger Bands:

```
//@version=6
indicator("MA", "", true)
maLengthInput = input.int(10, minval = 1)
bbFactorInput = input.float(1.5, minval = 0, step = 0.5)
ma      = ta.sma(close, maLengthInput)
bbWidth = ta.stdev(ma, maLengthInput) * bbFactorInput
bbHi    = ma + bbWidth
bbLo    = ma - bbWidth
plot(ma)
plot(bbHi, "BB Hi", color.gray)
plot(bbLo, "BB Lo", color.gray)
```

The input widgets for floats are similar to the ones used for integer inputs:

## Boolean input

Let's continue to develop our script further, this time by adding a boolean input to allow users to toggle the display of the BBs:

```
//@version=6
indicator("MA", "", true)
maLengthInput = input.int(10,    "MA length", minval = 1)
bbFactorInput = input.float(1.5, "BB factor", inline = "01", minval = 0, step = 0.5)
showBBInput   = input.bool(true, "Show BB",   inline = "01")
ma      = ta.sma(close, maLengthInput)
bbWidth = ta.stdev(ma, maLengthInput) * bbFactorInput
bbHi    = ma + bbWidth
bbLo    = ma - bbWidth
plot(ma, "MA", color.aqua)
plot(showBBInput ? bbHi : na, "BB Hi", color.gray)
plot(showBBInput ? bbLo : na, "BB Lo", color.gray)
```

## Boolean input (cont. 1)

Note that:
- We have added an input using [input.bool()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.bool) to set the value of showBBInput.
- We use the inline parameter in that input and in the one for bbFactorInput to bring them on the same line. We use "01" for its argument in both cases. That is how the Pine Script compiler recognizes that they belong on the same line. The particular string used as an argument is unimportant and does not appear anywhere in the “Inputs” tab; it is only used to identify which inputs go on the same line.
- We have vertically aligned the title arguments of our input.*() calls to make them easier to read.
- We use the showBBInput variable in our two [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls to plot conditionally. When the user unchecks the checkbox of the showBBInput input, the variable's value becomes false. When that happens, our [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls plot the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value, which displays nothing. We use true as the default value of the input, so the BBs plot by default.
- Because we use the inline parameter for the bbFactorInput variable, its input field in the “Inputs” tab does not align vertically with that of maLengthInput, which doesn't use inline.
