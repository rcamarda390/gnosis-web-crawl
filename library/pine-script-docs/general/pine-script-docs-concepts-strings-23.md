---
title: "Strings: Counting characters and substrings (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Counting characters and substrings (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-24.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Counting characters and substrings (cont. 1).

## Counting characters and substrings (cont. 1)

```
//@version=6
indicator("Counting characters demo")

if barstate.isfirst
    //@variable A single-cell table to display text.
    var table display = table.new(position.middle_center, 1, 1, color.teal)

    //@variable A literal string that uses one Em Space (U+2003) between each word.
    string testString1 = "This 'string' contains\n__ characters."

    //@variable A literal string that uses two En Spaces (U+2002) between each word.
    //          An En Space is half the width of an Em Space, so this string contains three extra characters
    //          to match the widths of each Em space in `testString1` and produce an identical output.
    string testString2 = "This  'string'  contains\n__  characters."

    // Count the number of characters in `testString1` and `testString2`.
    int length1 = str.length(testString1)
    int length2 = str.length(testString2)
    // Replace the "__" in `testString1` and `testString2` with string representations of `length1` and `length2`.
    testString1 := str.replace(testString1, "__", str.tostring(length1))
    testString2 := str.replace(testString2, "__", str.tostring(length2))

    // Concatenate both strings and two newline characters, then display the result in the table's cell.
    string displayString = testString1 + "\n\n" + testString2
    display.cell(0, 0, displayString, text_color = color.white, text_size = 50, text_halign = text.align_left)
```

Note that:
- A simple way to verify the added characters is to split the testString2 value into an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of substrings with [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split) and inspect the array’s elements. See the [Splitting strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) section to learn more about this function.

## Counting characters and substrings (cont. 2)

The [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length) function is also useful for counting the number of substrings of any size contained within a string’s sequence, which is helpful information when [replacing substrings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) or performing custom routines that depend on recurring characters.

The following example defines a countSubstrings() function, which uses [str.replace_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace_all) and [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length) to count the number of times a target substring occurs within a specified source value. The function creates a modified copy of the source with all instances of the target removed, then calls [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length) to measure the length of each separate string. It calculates the number of target occurrences by dividing the length difference in the original and reduced strings by the length of the substring.

The script uses [str.repeat()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.repeat) to generate a “string” value that [repeats](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) the sequence aba a pseudorandom number of times with baab inserted between each instance, then counts all occurrences of the substring ab in the result with a countSubstrings() call. It then displays a [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) message containing the repeated sequence and the total number of ab substrings in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane:
