---
title: "Strings: Counting characters and substrings (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Counting characters and substrings (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-25.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Counting characters and substrings (cont. 3).

## Counting characters and substrings (cont. 3)

```
//@version=6
indicator("Counting substrings demo", overlay = true)

//@function Counts the number of times a `target` substring occurs within the specified `source`.
countSubstrings(string source, string target) =>
    //@variable A copy of the `source` string with all instances of the `target` removed.
    string reduced = str.replace_all(source, target, "")
    // Count the characters in the `source`, `target`, and `reduced` strings.
    int sourceLength  = str.length(source)
    int targetLength  = str.length(target)
    int reducedLength = str.length(reduced)
    // Calculate the difference between `sourceLength` and `reducedLength` relative to the `targetLength`.
    // This value represents the number of `target` substrings inside the original `source`.
    (sourceLength - reducedLength) / targetLength

//@variable A string containing `aba` repeated a pseudorandom number of times with `baab` inserted between each instance.
string randString = str.repeat("aba", int(math.random(1, 8)), "baab")

//@variable The number of times the `ab` sequence occurs in the `randString`.
int count = countSubstrings(randString, "ab")

// Log a formatted message containing the `randString` and `count` values in the Pine Logs pane.
log.info("randString: {0},  count: {1,number,#}", randString, count)
```

Note that:
- This script uses the second overload of [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info), which shares the same signature as [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) but logs a formatted message instead of returning a value. See the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page to learn more about the log*() functions.

## Checking for substrings

The [str.contains()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.contains) function searches a source string for a specified substring, returning a “bool” value representing whether it found the substring. Two similar functions, [str.startswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.startswith) and [str.endswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.endswith), check whether the source starts and ends with a specified substring.

These functions have the following signatures:

```

str.contains(source, str) → bool

str.startswith(source, str) → bool

str.endswith(source, str) → bool
```

Where:
- source is the “string” value that the function searches to find the substring.
- str is a “string” value containing the substring to find in the source. The [str.contains()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.contains) function returns true if the source contains at least one instance of the substring. The [str.startswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.startswith) function returns true only if the source starts with the substring, even if the substring exists elsewhere in the character sequence. Likewise, [str.endswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.endswith) returns true only if the source ends with the substring.

These functions are convenient when a script needs to check whether a substring exists but does not require the substring in additional calculations. Programmers often use these functions in conditional logic to control script behaviors based on a “string” value’s contents.
