---
title: "Strings: Splitting strings (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Splitting strings (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-28.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Splitting strings (cont. 3).

## Splitting strings (cont. 3)

Note that:
- The symbol strings in the array contain extra whitespaces, which are not visible in the table. However, in contrast to some other function parameters, the symbol parameter of [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) ignores leading and trailing whitespaces in its argument.
- The script uses [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) and [concatenation](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) to create the strings used for the table’s text.
- This script can fetch data from other contexts within a loop using “series string” symbol values because scripts allow dynamic requests by default. See the [Dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page for more information.

## Locating and retrieving substrings

The [str.pos()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.pos) function searches a source string for the first occurrence of a specified substring and returns an “int” value representing the position of its initial character boundary. The function’s signature is as follows:

```

str.pos(source, str) → int
```

Where:
- source is the “string” value to search for the first occurrence of the str substring.
- str is a “string” value representing the substring to locate in the source. If the argument is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) or an empty “string” value, the function returns 0 (the first possible position).

The [str.substring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.substring) function retrieves a substring from a source value at specified character positions. This function has the following signatures:

```

str.substring(source, begin_pos) → string

str.substring(source, begin_pos, end_pos) → string
```

Where:
- source is the “string” value containing the substring.
- begin_pos is an “int” value representing the position of the substring’s first character in the source, where the numbering starts from zero. If the value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the function sets the initial position to 0. The script raises an error if the specified position is invalid.
- The end_pos is an “int” value representing the position after the substring’s last character in the source. This position is exclusive, meaning the returned value does not contain this position’s character. If the value is not specified or represents a position outside the string’s length, the substring includes all characters from the begin_pos onward. If the value is less than the begin_pos, it causes a runtime error.
