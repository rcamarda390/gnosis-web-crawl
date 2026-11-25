---
title: "Strings: Converting values to strings (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Converting values to strings (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-10.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Converting values to strings (cont. 3).

## Converting values to strings (cont. 3)

Note that:
- The # and 0 tokens control the digits in the represented numbers in a similar way, but with different behaviors for leading and trailing zeros, as shown above. The 0 token always includes a digit at the specified decimal place, even for a leading or trailing zero, whereas the # token allows a leading or trailing digit only if it is nonzero.
- The format argument requires a # or 0 token for each fractional digit in a converted number. These tokens are optional for extra whole digits, because [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) includes the necessary digits automatically.
- A single , token adds repeated comma separation to whole digits. In the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) call with the format "0000,000.##", the token specifies that the result includes a dividing comma for every set of three digits to the left of the decimal point.
- When the % token is at the end of the formatting string, the representation multiplies numbers by 100 to express them as percentages, as shown by the example that uses "#.####%".

TipScripts can convert a numeric “string” value back to a “float” value with [str.tonumber()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tonumber). When converting strings to numbers with this function, the value’s character sequence can include only ASCII digits, a sign symbol at the beginning (+ or -), and a single period for the decimal point (.). If the specified “string” value does not represent a number with this format, the function returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). For example, the function can convert "1234.50" to a “float” value, but it cannot convert strings such as "$1,234.50".

## Formatting strings

The [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) function can combine multiple “int”, “float”, “bool”, “string”, or array arguments into one output string in a specified format. Using this function is a simpler alternative to creating multiple separate strings and combining them with repeated [concatenation](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) operations. Below is the function’s signature:

```

str.format(formatString, arg0, arg1, ...) → string
```

NoteThe second overloads of all log.*() functions have the same parameter signature and formatting behaviors as [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format). However, they generate logs with formatted text instead of returning usable strings. See the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page to learn more about these functions.

The formatString parameter accepts a “string” value that defines the format of the returned string, where the placeholders in curly brackets ({}) refer to the function call’s additional arguments. The placeholder "{0}" represents the first additional argument arg0, "{1}" represents arg1, and so on. The function replaces each placeholder in the formatString with a string representation of the corresponding argument. For instance, the call str.format("The timeframe multiplier is {0}", timeframe.multiplier) on a 1D chart returns "The timeframe multiplier is 1".
