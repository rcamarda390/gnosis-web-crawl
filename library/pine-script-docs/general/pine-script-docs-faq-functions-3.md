---
title: "Functions: How can I control the precision of values my script displays?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Functions: How can I control the precision of values my script displays?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-4.md
---

# Functions

> Source: https://www.tradingview.com/pine-script-docs/faq/functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Functions: How can I control the precision of values my script displays?.

## How can I control the precision of values my script displays?

The precision and format arguments in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement control the number of decimals in the values that a script displays.

By default, scripts use the precision of the price scale. To display more decimal places, specify a precision argument that exceeds the value of the current price scale.

## How can I control the precision of values used in my calculations?

The math.round(number, precision) variation of the [math.round()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.round) function rounds values according to a specified precision. Alternatively, the [math.round_to_mintick()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.round_to_mintick) function rounds values to the nearest tick precision of the chart’s symbol.

## How can I round to ticks?

To round values to the tick precision of a chart’s symbol, use the function [math.round_to_mintick()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.round_to_mintick). To convert the resulting number to a string, use str.tostring(myValue, format.mintick) to first round the number to tick precision and then return its string representation, where myValue is the number to convert into a rounded string.

## How can I abbreviate large values?

There are different ways to abbreviate large numerical values, such as volume. For instance, the number 1,222,333.0 can be simplified to 1.222M. Here are some methods to accomplish this:

Apply a global setting

Use the argument format = format.volume within either the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statements. Using this setting, displays all values in the script in their abbreviated forms.

Abbreviate specific values

To abbreviate only certain values for string display, use the str.tostring(value, format.volume) function.

Use a custom function

To specify a custom precision or abbreviate values up to trillions, use a custom function. In the following example script, the [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) abbreviateValue() divides the value by a power of ten based on its magnitude, and adds an abbreviation letter (K, M, B, or T) to represent the magnitude of the original value. The function also adds a subtle space between the value and the magnitude letter. The print() function displays the value on the chart for visualization.

## How can I abbreviate large values? (cont. 1)

```
//@version=6
indicator("Value abbreviation example")

// @function            Converts a numeric value into a readable string representation featuring the appropriate order
//                          of magnitude abbreviation (K, M, B, T).
// @param value         (float) The value to format.
// @param precision         (string) The numerical precision of the result. ("" for none, ".00" for two digits, etc.)
// @returns                 (string) The formatted value as a string with the appropriate abbreviation suffix.
abbreviateValue(float value, string precision) =>
    float digitsAmt = math.log10(math.abs(value))
    string formatPrecision = "#" + precision
    string result = switch
        digitsAmt > 12 => str.tostring(value / 1e12, formatPrecision + "  T")
        digitsAmt > 9  => str.tostring(value / 1e9,  formatPrecision + "  B")
        digitsAmt > 6  => str.tostring(value / 1e6,  formatPrecision + "  M")
        digitsAmt > 3  => str.tostring(value / 1e3,  formatPrecision + "  K")
        =>                str.tostring(value, "#" +  formatPrecision)

print(formattedString) =>
    var table t = table.new(position.middle_right, 1, 1)
    table.cell(t, 0, 0, formattedString, bgcolor = color.yellow)

print(abbreviateValue(volume, ".00"))
```
