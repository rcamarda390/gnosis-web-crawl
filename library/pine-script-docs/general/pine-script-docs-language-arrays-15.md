---
title: "Arrays: Sorting (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Sorting (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-16.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Sorting (cont. 2).

## Sorting (cont. 2)

The example script below defines an arbitrary [literal string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md), then uses the [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split) function to [split](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) the string and construct an array of substrings. Afterward, the script calls the [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) function to sort the array’s elements in ascending order. The script displays formatted text representing the original string, and the array’s structure before and after sorting, in a label on the last historical bar:

```
//@version=6
indicator("Sorting string arrays demo")

if barstate.islastconfirmedhistory
    //@variable A literal string to split at each `,` character.
    string originalStr = "abc,abC,Abc,ABC,{ABC},!,123,12.3, "

    //@variable References an array of substrings formed by splitting the original string at each comma.
    array<string> splitStrArray = str.split(originalStr, ",")

    //@variable A string to represent the original string and the array of substrings.
    string displayStr = str.format("Original string: ''{0}''\n\nSubstring array: {1}\n", originalStr, splitStrArray)

    // Sort the array in ascending order, based on the Unicode values of characters in each string.
    splitStrArray.sort()
    // Concatenate a string representing the sorted result.
    displayStr += str.format("Sorted array:    {0}\n", splitStrArray)

    // Display the final `displayStr` value's text in a label.
    label.new(
        bar_index, 0, displayStr, style = label.style_label_center, size = 30,
        textalign = text.align_left, text_font_family = font.family_monospace
    )
```

## Sorting (cont. 3)

Note that:
- The " " string appears first in the sorted array because standard whitespace and control characters have the lowest Unicode values (U+0000 - U+0020). The space character’s Unicode value is U+0020.
- ASCII digits (U+0030 - U+0039) have lower Unicode values than all letter characters. Therefore, the sorted array lists all strings that start with digits before those that start with letters.
- Uppercase ASCII letters (U+0041 - U+005A) have lower Unicode values than lowercase ASCII letters (U+0061 - U+007A). Therefore, strings that start with A appear before those that start with a in the sorted array.
- Some ASCII punctuation marks and symbols have lower Unicode values than ASCII letters or digits, and some others have Unicode values that are between or higher than those of such characters. For instance, the sorted array lists the "!" string before other strings except for " " because the Unicode value of ! is U+0021. By contrast, it lists the "{ABC}" string at the end because the { character’s Unicode value is U+007B.

Every [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) call directly changes the positions of elements in the original array, as demonstrated above. However, in some cases, a programmer might need to access an array’s elements in a sorted order without rearranging the array itself.
