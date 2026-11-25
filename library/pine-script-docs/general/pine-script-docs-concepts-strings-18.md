---
title: "Strings: Trimming whitespaces"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Trimming whitespaces."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-19.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Trimming whitespaces.

## Trimming whitespaces

The [str.trim()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.trim) function copies a source string and removes leading and trailing whitespace characters, including the standard space ( ), newline (\n), and tab space (\t). Below is the function’s signature:

```

str.trim(source) → string
```

This simple example demonstrates the [str.trim()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.trim) function’s behavior. The script creates a [literal string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) containing different types of whitespaces at the start and end of the character sequence. Then, it uses [str.trim()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.trim) to create a new “string” value with those characters removed. The script [formats](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) both values into a single string, then displays the result in a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on the last historical bar:

```
//@version=6
indicator("Trimming whitespaces demo")

if barstate.islastconfirmedhistory
    //@variable A literal string containing space, newline, and tab characters.
    string originalString = "\n\n\t\tABC DEF\t  \n\n   "
    //@variable A copy of the `originalString` that contains only `ABC DEF` without the other whitespaces.
    string trimmedString = str.trim(originalString)

    //@variable A formatted string containing the `originalString` and `trimmedString` values.
    string displayText = str.format("Original: \"{0}\"\n---\n\nTrimmed: \"{1}\"", originalString, trimmedString)

    // Draw a label to show the `displayText`.
    label.new(bar_index, 0, displayText, style = label.style_label_center, size = 30, textalign = text.align_left)
```

## Trimming whitespaces (cont. 1)

Note that:
- The [str.trim()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.trim) function removes only the ASCII whitespaces to the left of the first non-whitespace character and the right of the last non-whitespace character. It does not remove whitespaces between other characters.
- The formatting string in the [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) call uses \" to include quotation marks around the originalString and trimmedString values in the displayed text. See the [Escape sequences](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) section above for more information.

The [str.trim()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.trim) function is particularly helpful when supplying calculated or input strings to built-in functions that process “string” arguments, because some function parameters require values without leading or trailing whitespaces.

The following example creates an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of timeframe strings by [splitting](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) the value of a [text area input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) based on its comma characters. Within a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), the script uses each element from the array in a [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) call to retrieve an opening time, then [concatenates](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) a [formatted date and time](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) with the displayText.
