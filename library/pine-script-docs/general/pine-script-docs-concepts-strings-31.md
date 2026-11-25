---
title: "Strings: Matching patterns"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-32.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns.

## Matching patterns

Pine scripts can dynamically match and retrieve substrings using the [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) function. In contrast to the other str.*() functions, which only match sequences of literal characters, the [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) function uses [regular expressions (regex)](https://en.wikipedia.org/wiki/Regular_expression) to match variable character patterns. The function’s signature is as follows:

```

str.match(source, regex) → string
```

Where:
- source is the “string” value containing the sequence to match using the regular expression.
- regex is a “string” value representing the regular expression that specifies the pattern to match in the source. The function returns the first substring that follows the match pattern. If the regex does not match any substring in the source, the function returns an empty string.

TipUsing [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) requires a basic understanding of regular expressions and how they work. The tables in the [next section](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) provide a detailed overview of the syntax supported by Pine’s regex engine to help you make the most of this function.

Because the [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) function matches patterns in a string’s character sequence rather than strictly literal characters, a single call to this function can perform a wide range of text-matching tasks that would otherwise require multiple calls to other str.*() functions or custom operations.

## Matching patterns (cont. 1)

For example, this script requests data from a [FINRA Short Sale Volume](https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data) series for a specified symbol. It uses separate [str.startswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.startswith) calls to check whether the symbol string has one of the supported exchange prefixes. It locates and removes the exchange prefix with [str.pos()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.pos) and [str.substring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.substring), constructs a FINRA ticker ID with [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) and [logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) its value, then executes the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call only if one of the [str.startswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.startswith) calls returns true. The script plots the retrieved data on the chart as columns:
