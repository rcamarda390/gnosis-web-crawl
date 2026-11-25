---
title: "Strings: Splitting strings"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Splitting strings."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-27.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Splitting strings.

## Splitting strings

The [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split) function splits a single “string” value into one or more substrings based on a separator substring in the value’s character sequence, then collects the results in an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). Below is the function’s signature:

```

str.split(string, separator) → array<string>
```

Where:
- The specified string is the value to divide into substrings.
- The separator is a “string” value containing the characters that divide each substring. The resulting [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) does not include the separator in its elements. If the value is empty, the function splits the string into single-character substrings.

The [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split) function returns an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) of strings, unlike the other str.*() functions. Scripts can use array.*() functions on these arrays, or iterate through them directly with [for…in](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loops. Programmers often use [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split) to process “string” inputs and parameters that represent lists of arguments for [dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) and other calculations.

## Splitting strings (cont. 1)

The following script requests data from several contexts based on a [text area input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) containing a comma-separated list of symbols. First, the script splits the input value based on its commas with [str.split()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.split) to construct an array of symbol strings. Then, it uses a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to iterate over the array’s contents, request data for each symbol, and populate a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) with the results. Additionally, the table’s first row contains a “string” representation of the array of symbols:

## Splitting strings (cont. 2)

```
//@version=6
indicator("Splitting strings demo")

//@variable A string containing a list of symbols separated by commas and optional spaces.
string symbolListInput = input.text_area("AAPL, NVDA, MSFT, AMZN, SPY")

//@variable An array of symbols created by splitting the `symbolListInput` by its commas.
var array<string> symbolsArray = str.split(symbolListInput, ",")

if barstate.islast
    //@variable A two-column table with a row for each `symbolsArray` item.
    var table display = table.new(position.middle_center, 2, symbolsArray.size() + 1)

    // Initialize a merged cell to show the `symbolsArray`.
    display.cell(
         0, 0, "Symbols:\n" + str.tostring(symbolsArray), bgcolor = color.blue, text_color = color.white,
         text_size = 30
     )
    display.merge_cells(0, 0, 1, 0)

    // Loop through the `symbolsArray`.
    for [i, symbol] in symbolsArray
        //@variable The `close` value requested for the `symbol` on the chart's timeframe.
        float requestedValue = request.security(symbol, timeframe.period, close)
        // Initialize a cell for the `symbol` and a "string" representing the `requestedValue`.
        display.cell(0, i + 1, symbol, text_color = chart.fg_color, text_size = 20)
        display.cell(1, i + 1, str.tostring(requestedValue), text_color = chart.fg_color, text_size = 20)
```
