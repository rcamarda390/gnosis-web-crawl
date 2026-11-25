---
title: "Variables and operators: Why do the OHLC built-ins sometimes return different values than the ones shown on the chart? ("
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/variables-and-operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variables and operators: Why do the OHLC built-ins sometimes return different values than the ones shown on the chart? (."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-variables-and-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-variables-and-operators-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-variables-and-operators-5.md
---

# Variables and operators

> Source: https://www.tradingview.com/pine-script-docs/faq/variables-and-operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variables and operators: Why do the OHLC built-ins sometimes return different values than the ones shown on the chart? (.

## Why do the OHLC built-ins sometimes return different values than the ones shown on the chart? (cont. 1)

```
//@version=6
indicator("Different tick values example", overlay = true, precision = 10)

// @function Rounds each OHLC value to the nearest minimum tick size.
// @returns  A tuple containing the rounded values.
OHLCToMinTick() =>
    [math.round_to_mintick(open), math.round_to_mintick(high), math.round_to_mintick(low), math.round_to_mintick(close)]

//@function Checks whether two float values are equal or not.
//@param    v1 (series float) The first value to compare.
//@param    v2 (series float) The second value to compare.
//@returns  The color blue if the values are equal or red otherwise.
getTickColor(series float v1, series float v2) =>
    color result = v1 != v2 ? color.red : color.blue

// Round each OHLC value to the nearest mintick size.
[o, h, l, c] = OHLCToMinTick()

// Plot the original and rounded values of each OHLC component in the data window.
// If a value and its rounded counterpart are not equal, color the plot red. Otherwise, color it blue.
plot(o,     "o",     getTickColor(o, open),  display = display.data_window)
plot(open,  "open",  getTickColor(o, open),  display = display.data_window)
plot(h,     "h",     getTickColor(h, high),  display = display.data_window)
plot(high,  "high",  getTickColor(h, high),  display = display.data_window)
plot(l,     "l",     getTickColor(l, low),   display = display.data_window)
plot(low,   "low",   getTickColor(l, low),   display = display.data_window)
plot(c,     "c",     getTickColor(c, close), display = display.data_window)
plot(close, "close", getTickColor(c, close), display = display.data_window)

// If any of the original and rounded values of OHLC components are not equal, set the background color to red.
bgcolor(o != open or h != high or l != low or c != close ? color.new(color.red, 90) : na)
```

## Why do some logical expressions not evaluate as expected when ​na​ values are involved?

In Pine Script, every type of variable can take an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value – except Boolean variables, which can only be true or false. Here, [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) stands for “not available”, and signifies the absence of a value, similar to NULL in other programming languages.

Although Boolean values themselves cannot be [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), logical expressions that evaluate to true or false can depend on variables of other types that can be [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

This behavior can cause unexpected outcomes because any valid logical comparison that includes [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values always returns false.

The following example script evaluates a single comparison where one value is always [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). The user can choose which comparison to evaluate from a set. A label displays the chosen comparison and its result.

```
//@version=6
indicator("`na` example")
string conditionInput = input.string("a != b", "Condition", options=["a != b","a == b", "a > b", "a < b"])
int a = 1
int b = na
bool condition = switch conditionInput
    "a != b" => a != b
    "a == b" => a == b
    "a > b"  => a > b
    "a < b"  => a < b

if barstate.islastconfirmedhistory
    string conditionText = condition ? "true" : "false"
    label.new(
      x = bar_index,
      y = high,
      text = "a = 1\nb = na\n" + conditionInput + ": " + conditionText,
      color = condition ? color.green : color.red,
      textcolor = color.new(chart.fg_color, 0),
      style = label.style_label_down,
      size = size.large
      )
```
