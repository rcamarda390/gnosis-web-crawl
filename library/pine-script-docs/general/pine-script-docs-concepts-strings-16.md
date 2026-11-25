---
title: "Strings: Replacing substrings (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Replacing substrings (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-17.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Replacing substrings (cont. 2).

## Replacing substrings (cont. 2)

```
//@version=6
indicator("Replacing substrings demo")

if barstate.isfirst
    //@variable A string containing the sequence `Hello world!`.
    string originalString = "Hello world!"
    //@variable A copy of the `originalString` with `!` replaced by `!!!`.
    string changePunctuation = str.replace(originalString, "!", "!!!")
    //@variable A copy of the `originalString` with the second `o` replaced by `0`.
    string changeLetter = str.replace(originalString, "o", "0", 1)
    //@variable A copy of the `originalString` with all `l` characters replaced by 1.
    string changeLetters = str.replace_all(originalString, "l", "1")
    //@variable A copy of the `originalString` with all zero-width boundaries replaced by `\n-`.
    string insertNewlines = str.replace_all(originalString, "", "\n")
    //@variable A copy of the `originalString` without changes, as `H` does not occur two times.
    string unchanged = str.replace(originalString, "H ", "_", 1)

    //@variable A formatting string with the following initial structure: `{0}\n{1}\n{2}\n{3}\n{4}\n{5}`.
    //          The script creates the string by replacing zero-width boundaries in the sequence `012345` with
    //          `}\n{` using `str.replace_all()`, then removing the extra `}\n` and `\n{` from the start and end of the
    //          call's result with two additional `str.replace()` calls.
    string formatString = str.replace(str.replace(str.replace_all("012345", "", "}\n{"), "}\n", ""), "\n{", "", 5)

    // Create a copy of the `formatString` with the first `}` replaced by `}\n-----------------------`, then reassign
    // the variable to use that copy.
    formatString := str.replace(formatString, "}", "}\n-----------------------")

    //@variable A formatted string containing the original and modified "Hello world!" strings.
    string displayText = str.format(
         formatString, originalString, changePunctuation, changeLetter, changeLetters, insertNewlines, unchanged
     )

    // Draw a label anchored to the latest bar's opening time to show the `displayText`.
    label.new(
         math.max(last_bar_time, chart.right_visible_bar_time), 0, displayText, xloc.bar_time,
         style = label.style_label_center, size = 20
     )
```

## Replacing substrings (cont. 3)

Note that:
- Each str.replace*() call creates an independent, modified copy of the specified source value. Because each modification of the originalString is assigned to a separate variable, each value does not contain changes from previous str.replace*() calls.
- The str.replace*() functions can replace zero-width boundaries when the target is an empty string, as shown by the formatString declaration. The [str.replace_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace_all) call inserts }\n{ around every character in the literal string "012345".

TipWhen using [str.replace()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace), knowing the precise number of substrings within the source value helps ensure correct results. A simple way to count substrings is to remove them with [str.replace_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace_all), then measure the difference in length relative to the length of the removed substring. See the [Counting characters and substrings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) section to learn more.
