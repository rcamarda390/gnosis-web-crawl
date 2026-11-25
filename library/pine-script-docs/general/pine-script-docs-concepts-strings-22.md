---
title: "Strings: Repeating sequences (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Repeating sequences (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-23.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Repeating sequences (cont. 4).

## Repeating sequences (cont. 4)

Note that:
- The [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.cell) call uses [text.align_left](https://www.tradingview.com/pine-script-reference/v6/#const_text.align_left) as the text_halign argument and [font.family_monospace](https://www.tradingview.com/pine-script-reference/v6/#const_font.family_monospace) as the text_font_family argument to align the text lines to the left with relatively uniform character width.
- The formatted string from each makeLine() call uses the \n [escape sequence](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) at the end to add a line terminator.

## String inspection and extraction

Several built-in str.*() functions allow scripts to measure a “string” value, check for substrings and retrieve their positions, split a string into several substrings, and extract substrings based on positions or match patterns. These functions include [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length), [str.contains()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.contains), [str.startswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.startswith), [str.endswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.endswith), [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split), [str.pos()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.pos), [str.substring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.substring), and [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match).

The sections below explain these functions and some helpful techniques to use them effectively.

## Counting characters and substrings

The [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length) function measures the length of a specified “string” value, returning an “int” value representing the number of characters in the argument’s character sequence. It has the following signature:

```

str.length(string) → int
```

This function detects every character within a “string” value’s sequence, even those that are hard to see, such as leading or repeated spaces, line terminators, and invisible characters like U+200B (Zero Width Space).

For example, this simple script declares two variables with assigned [literal strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) and measures their length. The script creates the first “string” value using Em Space characters (U+2003), and creates the second using En Space characters (U+2002) instead. It measures the length of both strings with [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length), creates modified strings with the "__" parts [replaced](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) by the length values, then [concatenates](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) the results for display in a single-cell [table](https://www.tradingview.com/pine-script-reference/v6/#type_table).

Although the two strings look identical in the output, their lengths differ because one En Space is equivalent to half the width of one Em Space, meaning the second string must include two En Spaces between each word to match the width of each Em Space in the first string:
