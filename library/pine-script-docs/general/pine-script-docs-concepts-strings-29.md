---
title: "Strings: Locating and retrieving substrings (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Locating and retrieving substrings (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-30.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Locating and retrieving substrings (cont. 3).

## Locating and retrieving substrings (cont. 3)

Note that:
- The first [str.substring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.substring) call does not include the character at the position specified by dividerPos. Its result contains only the characters from position 0 to dividerPos - 1.

It’s important to emphasize that the [str.pos()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.pos) function only finds the first occurrence of a specified substring. However, in some cases, programmers might require the positions of the substring’s other occurrences. One way to achieve this result is by repeatedly reducing a “string” value with [str.substring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.substring) and locating the substring in the new value with [str.pos()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.pos).

The advanced example script below contains a getPositions() function that returns an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing every substring position within a specified source. The function first uses [str.pos()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.pos) to get the position of the first substring and creates an array containing that value with [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from). If the initial position is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the function removes all characters up to the substring’s end position with [str.substring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.substring). Then, it executes a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop that repeatedly locates the substring, pushes the calculated position into the array, and reduces the character sequence. The loop stops only after the array contains the position of every substring in the source value.

## Locating and retrieving substrings (cont. 4)

On the first bar, the script uses the function to analyze substring occurrences in four arbitrarily selected strings, then logs [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) messages containing the results in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane:
