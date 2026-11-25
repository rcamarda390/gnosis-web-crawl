---
title: "Strings: Locating and retrieving substrings (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Locating and retrieving substrings (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-29.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Locating and retrieving substrings (cont. 1).

## Locating and retrieving substrings (cont. 1)

For example, the begin_pos value of the substring "Trading" in the string "TradingView" is 0, because the substring starts at the source string’s first character position. The end_pos value is 7, because the substring’s last character (g) is at position 6, and end_pos represents the position after that character. To retrieve only the first character of a string as a substring, use a call such as str.substring("TradingView", 0, 1).

Programmers often use these functions together by retrieving positional values with [str.pos()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.pos) and then using those values to extract substrings with [str.substring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.substring) for additional calculations. This technique is an efficient alternative to [matching patterns](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) for substrings at specific positions that have unique characters.

The following simple script uses these functions to extract the “area” and “location” parts of the [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) variable’s IANA identifier. The script calls [str.pos()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.pos) to get the position of the / character in the [time zone string](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), which it assigns to the dividerPos variable. Then, it uses that variable in two [str.substring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.substring) calls. The first call retrieves the substring from position 0 to dividerPos, and the second retrieves the substring from the position at dividerPos + 1 to the end of the string.

## Locating and retrieving substrings (cont. 2)

The script displays the IANA identifier, the retrieved substrings, and the [formatted date and time](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) of the latest execution in a single-cell [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the last bar:

```
//@version=6
indicator("Locating and retrieving substrings demo", overlay = true)

if barstate.islast
    //@variable A single-cell table to show the `displayText`.
    var table display = table.new(position.bottom_right, 1, 1, frame_color = chart.fg_color, frame_width = 1)

    //@variable The position of the `/` character in the exchange time zone's IANA identifier.
    var int dividerPos = str.pos(syminfo.timezone, "/")
    //@variable The `syminfo.timezone` substring from position 0 to `dividerPos`.
    //          This substring epresents the "area" part of the time zone identifier.
    //          The character at `dividerPos` is not included.
    var string areaString = str.substring(syminfo.timezone, 0, dividerPos)

    //@variable The `syminfo.timezone` substring from `dividerPos + 1` to the end of the string, without low lines.
    //          This substring represents the "location" part of the time zone identifier.
    var string locationString = str.replace_all(str.substring(syminfo.timezone, dividerPos + 1), "_", " ")

    //@variable A string representing the latest execution's date and time in the chart's time zone.
    string formattedTime = str.format_time(timenow, "HH:mm:ss 'on' MMM d, yyyy")

    //@variable A formatted string containing `syminfo.timezone`, `areaString`, `locationString`, and `formattedTime`.
    string displayText = str.format(
         "IANA identifier: {0}\n\nArea: {1}\nLocation: {2}\n\nTime of latest tick: {3}",
         syminfo.timezone, areaString, locationString, formattedTime
     )
    // Initialize the table cell with the `displayText`.
    display.cell(0, 0, displayText, text_size = 24, text_color = chart.fg_color)
```
