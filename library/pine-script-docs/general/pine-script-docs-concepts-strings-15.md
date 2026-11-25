---
title: "Strings: Replacing substrings"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Replacing substrings."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-16.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Replacing substrings.

## Replacing substrings

The [str.replace()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace) function searches a specified source string for the nth non-overlapping occurrence of a given substring, then returns a copy of the original string containing a specified replacement at that substring’s position.

The [str.replace_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace_all) function searches the source for every non-overlapping occurrence of the substring and replaces each one in its returned value.

Below are the functions’ signatures:

```

str.replace(source, target, replacement, occurrence) → string

str.replace_all(source, target, replacement) → string
```

Where:
- source is the “string” value containing the substrings to replace with a specified replacement.
- target is the substring replaced by the replacement in the returned copy. If the source value does not contain the substring, the function returns a copy of the value without modification.
- replacement is the substring inserted in place of the required target occurrences in the result.
- The occurrence parameter for [str.replace()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace) specifies which non-overlapping occurrence of the target is swapped for the replacement in the result. The default value is 0, meaning the function replaces the first occurrence of the target. If the specified occurrence does not exist in the source value, the function returns a copy of the value without modification.

## Replacing substrings (cont. 1)

The following script demonstrates the effects of [str.replace()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace) and [str.replace_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace_all) calls on a string containing the sequence Hello world!. Additionally, it calls these functions to define the formatString value for a [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) call, which formats all the replacement results into a single “string” value. The script displays the formatted text inside a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) anchored to the latest bar’s opening time:
