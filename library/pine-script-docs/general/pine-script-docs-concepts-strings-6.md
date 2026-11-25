---
title: "Strings: Concatenation"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Concatenation."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-7.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Concatenation.

## Concatenation

The [+](https://www.tradingview.com/pine-script-reference/v6/#op_+) and [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operators signify concatenation when the operands are strings. A concatenation operation appends the second operand’s character sequence to the first operand’s sequence to form a new, combined “string” value.

For example, this script declares a concatString variable that holds the result of a concatenation operation. After declaring the variable, it uses the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator to concatenate additional strings and reassign the variable’s value. Then, the script calls [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) to show the result in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane:

```
//@version=6
indicator("Concatenation demo", overlay = true)

if barstate.isfirst
    // Declare two variables that hold concatenated literal strings.
    string value1 = "\n\nThis 'string' is " + "the result "
    string value2 = "of multiple " + "concatenation operations."

    //@variable A string produced by concatenating `value1`, `value2`, and four literal strings.
    string displayText = value1 + value2 + "\n"

    // Use two concatenation assignments to create new strings from `displayText` and literal strings.
    displayText += "\nEach operation creates a new 'string' in memory that"
                     + " combines the character sequences of the operands"
    displayText += " without modifying the original values."
    // Log the `displayText` in the Pine Logs pane.
    log.info(displayText)
```

## Concatenation (cont. 1)

Note that:
- Strings are immutable and cannot change. Therefore, every concatenation operation creates a new “string” value in memory. The operation does not modify either “string” operand directly.
- Another, more advanced way to combine strings is to collect them inside an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) and use the [array.join()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.join) function. For more information, see the [Joining](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section of the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) page.
- In many cases, programmers can efficiently create formatted strings with [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) instead of combining individual strings with concatenation or joining. See the [Formatting strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) section to learn more.

## String conversion and formatting

Programmers can use strings to represent data of virtually any type as human-readable character sequences. Converting data to strings allows scripts to perform many helpful tasks, including:
- Displaying dynamic prices and calculations as text inside [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md), or [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md).
- Creating [alert](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) messages containing realtime market and indicator information.
- Logging [debug](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) messages containing calculated script information in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane.
- Performing custom calculations and logic, such as constructing symbol or timeframe strings for [data requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md).
