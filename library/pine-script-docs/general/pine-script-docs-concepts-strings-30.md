---
title: "Strings: Locating and retrieving substrings (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Locating and retrieving substrings (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-31.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Locating and retrieving substrings (cont. 5).

## Locating and retrieving substrings (cont. 5)

```
//@version=6
indicator("Locating multiple substrings demo", overlay = true)

getPositions(string source, string substring) =>
    //@variable The position of the first occurrence of the `substring`.
    int firstPos = str.pos(source, substring)
    //@variable An array containing the starting position of each `substring` occurrence in the `source`.
    array<int> positions = array.from(firstPos)

    // Search for extra positions if `firstPos` is not `na`.
    if not na(firstPos)
        //@variable The length of the `substring`.
        int substringLength = str.length(substring)
        //@variable A substring of `source` from `firstPos + substringLength` onward.
        string reduced = str.substring(source, firstPos + substringLength)

        // Loop through the `positions` array.
        for pos in positions
            //@variable The end boundary position of the first `substring` occurrence in the `reduced` string.
            int newPos = str.pos(reduced, substring) + substringLength
            // Add a new element to the `positions` array and reduce the `reduced` string if `newPos` is not `na`.
            if not na(newPos)
                // Push `pos + newPos` into the `positions` array, allowing another iteration.
                // The `newPos` is added to the latest `pos` to get the actual position in the original `source`.
                positions.push(pos + newPos)
                // Assign the substring from `newPos` onward to the `reduced` variable.
                reduced := str.substring(reduced, newPos)
    positions

if barstate.isfirst
    // Define four arbitrary strings.
    string testStr1 = "NASDAQ:AAPL"
    string testStr2 = "1234321234321"
    string testStr3 = str.repeat(str.repeat("abc", 3, ", "), 2, " a")
    string testStr4 = str.format_time(time)

    // Get arrays containing the positions of various substrings in the four test strings.
    array<int> positions1 = getPositions(testStr1, "A")
    array<int> positions2 = getPositions(testStr2, "12")
    array<int> positions3 = getPositions(testStr3, ", ")
    array<int> positions4 = getPositions(testStr4, "-")

    //@variable The formatting string for all `log.info()` calls. The `{0}` placeholder is for apostrophes.
    string formatString = "Positions of {0}{1}{0} in {0}{2}{0}: {3}"

    // Log formatted results in the Pine Logs pane.
    log.info(formatString, "'", "A", testStr1, str.tostring(positions1))
    log.info(formatString, "'", "12", testStr2, str.tostring(positions2))
    log.info(formatString, "'", ", ", testStr3, str.tostring(positions3))
    log.info(formatString, "'", "-", testStr4, str.tostring(positions4))
```

## Locating and retrieving substrings (cont. 6)

Note that:
- Although the positions array starts with one element, the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop performs more than one iteration because Pine loops can have dynamic boundaries. After each execution of the [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) call, the positions array’s size increases, allowing a new iteration. Refer to the [Loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) page for more information.
- Each reduced version of the string starts at the position after the last character of the detected substring. The script identifies the end position by adding the substring’s [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length) value to its starting position.
