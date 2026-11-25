---
title: "Strings: Changing case"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Changing case."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-18.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Changing case.

## Changing case

The [str.upper()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.upper) and [str.lower()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.lower) functions create a copy of a source string with all ASCII letter characters converted to uppercase or lowercase variants, providing a convenient alternative to replacing specific characters with several str.replace*() calls. The [str.upper()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.upper) function replaces all lowercase characters with uppercase characters, and [str.lower()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.lower) does the opposite. These are the functions’ signatures:

```

str.upper(source) → string

str.lower(source) → string
```

This simple example demonstrates how these functions affect strings with standard letter characters. The script declares an originalString variable to hold a [literal string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md), uses [str.upper()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.upper) on that variable to create a copied string with all letters converted to uppercase, then calls [str.lower()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.lower) to make a copy with only lowercase characters. It logs all three strings in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane on the first bar:

## Changing case (cont. 1)

```
//@version=6
indicator("Changing case demo", overlay = true)

if barstate.isfirst
    //@variable A literal string containing the sequence `Hello World!`
    string originalString = "Hello World!"
    //@variable A copy of the `originalString` with all lowercase ASCII characters changed to uppercase characters.
    string uppercaseString = str.upper(originalString)
    //@variable A copy of the `uppercaseString` with all uppercase ASCII characters changed to lowercase characters.
    string lowercaseString = str.lower(uppercaseString)

    // Log a formatted message containing all three values.
    log.info("\n\nOriginal: {0}\nUppercase: {1}\nLowercase: {2}", originalString, uppercaseString, lowercaseString)
```

Note that these functions can only change the cases of ASCII letter characters. They cannot convert other Unicode letters outside the ASCII range. For example, this script attempts to create uppercase and lowercase versions of a “string” value containing “Mathematical Sans-Serif” Unicode characters using [str.upper()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.upper) and [str.lower()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.lower). As shown below, both function calls return identical copies of the value:

## Changing case (cont. 2)

```
//@version=6
indicator("Non-ASCII case demo", overlay = true)

if barstate.isfirst
    //@variable A literal string that uses Unicode characters in the "Mathematical Sans-Serif" family.
    string originalString = "𝖳𝗁𝗂𝗌 𝗌𝗍𝗋𝗂𝗇𝗀 𝗂𝗌 𝗎𝗇𝖺𝖿𝖿𝖾𝖼𝗍𝖾𝖽 𝖻𝗒 𝗍𝗁𝖾 𝖼𝖺𝗌𝖾-𝗌𝗐𝖺𝗉𝗉𝗂𝗇𝗀 𝖿𝗎𝗇𝖼𝗍𝗂𝗈𝗇𝗌!"

    // Call `str.upper()` and `str.lower()` to change the case of letters.
    // Although the characters in the `originalString` have the "Letter" property, they are not part of the standard
    // ASCII set. Consequently, these calls return unmodified strings.
    string uppercaseString = str.upper(originalString)
    string lowercaseString = str.lower(uppercaseString)

    // Log a formatted message containing all three values.
    log.info("\n\nOriginal: {0}\nUppercase: {1}\nLowercase: {2}", originalString, uppercaseString, lowercaseString)
```
