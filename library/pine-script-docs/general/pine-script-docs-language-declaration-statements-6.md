---
title: "Declaration statements: ​format​ and ​precision​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​format​ and ​precision​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-7.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​format​ and ​precision​.

## ​format​ and ​precision​

The format and precision parameters of the declaration statement control the default appearance of plotted numbers in the script’s status line, the price scales, and the data window.

The precision parameter determines the default number of fractional digits that the script shows for plotted values and the numbers in the price scale. It accepts a value from 0 to 16. This parameter affects the appearance of all plotted numbers except for those formatted using [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume), because the decimal precision rules of the built-in volume format supersede other precision settings. If the declaration statement does not include a precision argument, the script inherits its default precision settings from the main chart series, or from another script if it accesses one of that script’s plots using a [source input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md).

The format parameter determines whether the script displays plotted numbers and the numbers in the price scale using a price, percentage, or volume format, or if it inherits formatting settings from the chart or another script. The possible arguments are [format.price](https://www.tradingview.com/pine-script-reference/v6/#const_format.price), [format.percent](https://www.tradingview.com/pine-script-reference/v6/#const_format.percent), [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume) and [format.inherit](https://www.tradingview.com/pine-script-reference/v6/#const_format.inherit). The default is [format.inherit](https://www.tradingview.com/pine-script-reference/v6/#const_format.inherit).

Below, we list how a script formats plotted values when using each of these arguments:

format.price

## ​format​ and ​precision​ (cont. 1)

The script formats plotted values as whole numbers with two fractional digits by default. For example, a script that uses this argument and default precision settings formats a plot value of 122 as 122.00, and a value of 122.355 as 122.36. If a rounded value is greater than or equal to 1000, the script uses a comma as the thousands separator. For instance, it formats a value of 14489245 as 14,489,245.00. If a number is extremely large, the script formats it as a rounded value in [E notation](https://en.wikipedia.org/wiki/Scientific_notation#E_notation) (e.g., 1e+21).

format.percent

The script applies similar formatting rules to those defined by [format.price](https://www.tradingview.com/pine-script-reference/v6/#const_format.price), and it appends a percent sign (%) to express plotted values as percentages. By default, the format rounds plotted numbers to two fractional digits. For example, it formats the value 39.787 as 39.79%. This format does not recalculate values to express them as percentages. To represent a ratio as a percentage when using this format, multiply the value by 100 before plotting it.

format.volume

The script formats plotted numbers as abbreviated values that follow special precision rules. If a rounded value is greater than or equal to 1000, the script includes a letter representing a multiplied quantity: “K” for thousand, “M” for million, “B” for billion, or “T” for trillion. For example, it formats a plot value of 2474 as 2.47K, and a value of 14489245 as 14.49M. If a value is extremely large, the script displays a number with commas or E notation followed by “T”. For values less than 1000, the script displays those values rounded to the nearest whole number by default. Note that these formatting rules can apply to any plotted numbers; they are not limited to only volume values.

format.inherit
