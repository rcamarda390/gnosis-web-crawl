---
title: "Strings: Trimming whitespaces (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Trimming whitespaces (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-20.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Trimming whitespaces (cont. 2).

## Trimming whitespaces (cont. 2)

Although each item listed in the default string represents a valid timeframe, the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) call causes a runtime error. The script splits the value only by its commas, resulting in a leading space in each timeframes element after the first, and the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function does not allow whitespaces in its timeframe argument.

If the user enables the input to trim the input string (which is off by default), the script uses [str.trim()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.trim) to remove surrounding whitespaces from the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) call’s argument and prevent the formatting issue and the runtime error.

## Trimming whitespaces (cont. 3)

```
//@version=6
indicator("Invalid arguments with whitespaces demo", overlay = true)

//@variable A string containing a comma-separated list of timeframes.
string timeframesInput = input.text_area("1, 5, 15, 30, 60, 240, 720, 1D", "Timeframes")

//@variable A boolean variable that defines whether to trim the input string.
bool doTrimInput = input.bool(false, "Trim the \"Timeframes\" input string")

//@variable An array of timeframe substrings.
var array<string> timeframes = str.split(timeframesInput, ",")

//@variable A concatenated string containing formatted dates and times for each value in the `timeframes` array.
string displayText = "Opening times:"

for timeframe in timeframes
    //@variable A copy of the `timeframe` string with surrounding whitespaces removed.
    string trimmedTimeframe = str.trim(timeframe)
    //@variable The UNIX timestamp of the bar's opening time on the timeframe.
    //          This call causes a runtime error if the input string is not trimmed, because the argument contains
    //          a leading whitespace (e.g., " 5"), which is an *unsupported format* for timeframe strings.
    int timestamp = time(doTrimInput ? trimmedTimeframe : timeframe)
    // Add a new text line containing the `timestamp` formatted as a date and time in the exchange time zone.
    displayText += "\n" + timeframe + str.format_time(timestamp, " yyyy-MM-dd, HH:mm:ss")

// Draw a label at the bar's `high` with a tooltip showing the `displayText`.
label.new(bar_index, high, style = label.style_label_down, tooltip = displayText)
```
