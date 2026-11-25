---
title: "Strings: Formatting strings (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Formatting strings (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-12.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Formatting strings (cont. 3).

## Formatting strings (cont. 3)

The example below demonstrates how using apostrophes directly in formatting strings differs from inserting them via placeholders. The script uses the ' character directly in the [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) call’s formatString to define a quoted sequence, and it uses the {1} placeholder to insert the character from an extra argument without creating a quoted sequence. The script displays the resulting formattedString value in a single-cell [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the first bar:

```
//@version=6
indicator("Quotes in formatting strings demo")

if barstate.isfirst
    //@variable A concatenated formatting string that contains apostrophes and placeholders.
    string formatString =
         "Apostrophes in formatting strings signify quoted character sequences, which do not have special meaning."
         + "\n\nQuoting a placeholder includes its characters literally: '{0}'"
         + "\n\nInserting the apostrophe character from arguments does *not* create quoted sequences: {1}{0}{1}"
    //@variable A formatted string showing how using `'` directly differs from insertion via arguments.
    string formattedString = str.format(formatString, ticker.standard(), "'")

    //@variable A single-cell table to display the `formattedString`.
    table display = table.new(position.middle_center, 1, 1, color.purple)
    // Initialize the cell with white, left-aligned text.
    display.cell(0, 0, formattedString, text_color = color.white, text_halign = text.align_left, text_size = 20)
```

When a [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) call contains “int” or “float” arguments, the placeholders for those arguments in the formatString can include the number modifier followed by a formatting pattern for customized numeric formats (e.g., "{0,number,#.000}").

## Formatting strings (cont. 4)

The possible numeric formatting patterns are similar to those for the format parameter of [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring). They can contain #, 0, and . tokens to specify decimal precision; use the , token for comma separation; and include % at the end for percentage conversion. Alternatively, a placeholder can use one of the following keywords that specify predefined formatting patterns: integer, currency, or percent.

The script below demonstrates how different numeric formats in a formatString placeholder affect the formatted representation of a “float” value. On the last bar, the script generates a pseudorandom value between 0 and 10000 with [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random), uses several [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) calls to format the value in different ways, and displays the results in a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table):
