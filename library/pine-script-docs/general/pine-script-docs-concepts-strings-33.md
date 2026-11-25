---
title: "Strings: Matching patterns (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-34.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns (cont. 5).

## Matching patterns (cont. 5)

Note that:
- The caret (^) at the beginning of the regex string matches the beginning of the symbolInput.
- The (?:...) syntax in the regex string creates a non-capturing group.
- The pipe character (|) in the regex acts as an OR operator. The group matches only one of the character sequences separated by the character (BATS, NASDAQ, NYSE, or AMEX).
- The (?<=...) syntax defines a lookbehind assertion, which checks if the specified pattern precedes the match.
- The . (period) character has a special meaning in regex strings. It matches any character, excluding line terminators by default.
- The + (plus sign) character is a quantifier. It specifies that the previous token (.) must match one or more times.

The flexibility of regular expressions also allows [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) to perform advanced matching tasks that are impractical or infeasible with other str.*() functions.

For instance, suppose we want to create a script that executes [dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) for a list of symbols specified in a [text area input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), and we require a specific input format consisting of only valid ticker patterns, comma separators with optional space characters, and no empty items. This validation is difficult to achieve with the other str.*() functions because they rely on literal character sequences. However, with [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match), we can define a single regular expression that matches the input only if it meets our required formatting criteria.

## Matching patterns (cont. 6)

The script below demonstrates a single [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) function call that validates the format of an input list of symbols. The user-defined processList() function combines strings to form the following regex for matching the list value:

```

^ *(?:(?:\w+:)?\w+(?:\.\w+){0,2}!? *, *)*(?:\w+:)?\w+(?:\.\w+){0,2}!? *$
```

If the [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) call returns a non-empty string, meaning the constructed pattern matches the list argument, the processList() function uses [str.replace_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace_all) to remove all space characters, then calls [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split) to split the string based on its commas to create an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of symbol substrings. Otherwise, it raises a runtime error with the [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) function.

The script loops through the returned array of substrings to request data for each specified symbol and populate a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) with the results:
