---
title: "Type system: Value types (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Value types (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-16.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Value types (cont. 7).

## Value types (cont. 7)

Literal strings in Pine Script are sequences of characters enclosed by two ASCII quotation marks (") or apostrophes ('). For example:

```
"This is a literal string enclosed in quotation marks."

'This is a literal string enclosed in apostrophes.'
```

Quotation marks and apostrophes are functionally similar when used as the enclosing delimiters of literal strings. A string enclosed in quotation marks can contain any number of apostrophes. Likewise, a string enclosed in apostrophes can contain any number of quotation marks. For example:

```
"It's an example"

'The "Star" indicator'
```

A literal string can prefix some characters with the backslash character (\) to change their meaning. For example, applying a backslash to a quotation mark or apostrophe adds that character directly into a literal string’s sequence instead of treating the character as the end of the string:

```
'It\'s an example'

"The \"Star\" indicator"
```

Applying a backslash to the n or t characters in a literal string creates escape sequences for multiline text or indentation respectively, which scripts can render using plot*() functions, [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), or some [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). For example, this string represents multiline text with a single word per line:

```
"This\nString\nContains\nOne\nWord\nPer\nLine"
```

Scripts can use two operators, [+](https://www.tradingview.com/pine-script-reference/v6/#op_+) and [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=), to concatenate (combine) two separate strings. These operators create a new string containing the first operand’s character sequence followed by the second operand’s sequence. For example:

```
"This creates a " + "concatenated string."
```

## Value types (cont. 8)

The str namespace contains several built-in functions that perform string-based calculations or create new strings. For example, the script below calls [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) on each bar to create a formatted string containing representations of “float” price values, and it displays the result as multiline text in a label positioned at the bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) value:

```
//@version=6
indicator("Formatted string demo", overlay = true)

//@variable A "series string" value containing representations of the bar's OHLC prices.
string ohlcString = str.format("Open: {0}\nHigh: {1}\nLow: {2}\nClose: {3}", open, high, low, close)

// Draw a label to display the `ohlcString` value as multiline text at the bar's `high` value.
label.new(bar_index, high, ohlcString, textcolor = color.white)
```

Several built-in variables that contain symbol and timeframe information store “string” values, e.g., [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid), [syminfo.currency](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.currency), and [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period).

For detailed information about Pine strings and the built-in str.*() functions, refer to the [Strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) page. To learn more about displaying text from strings, see the [Text and shapes](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) and [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pages.

#### Enum types
