---
title: "Strings: Repeating sequences"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Repeating sequences."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-21.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Repeating sequences.

## Repeating sequences

The [str.repeat()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.repeat) function creates a “string” value that repeats a source string’s character sequence a specified number of times, providing a convenient way to construct strings with repetitive character patterns. Below is the function’s signature:

```

str.repeat(source, repeat, separator) → string
```

Where:
- source is the “string” value containing the character sequence to repeat in the result.
- repeat is an “int” value specifying the number of times the function repeats the source sequence. If the value is 0, the function returns an empty string.
- separator is an optional “string” value containing a character sequence to insert between each repeated instance of the source sequence. The default value is an empty string, meaning the function repeats the source sequence without inserting additional characters.

The following script formats two numbers – the [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4) price and its [Simple Moving Average](https://www.tradingview.com/support/solutions/43000696841/) – with a variable number of fractional digits. The minimum and maximum number of fractional digits are set by user inputs. The script uses a [str.repeat()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.repeat) call to repeat 0 characters to create a pattern for the required digits, and another call that repeats # characters to create a pattern for the optional digits, which are displayed only if they are nonzero. The script then [concatenates](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) these patterns into one pattern and uses that in a [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) call to format the two numbers.

## Repeating sequences (cont. 1)

The script calls [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) to log the constructed formatString on the first bar, and it displays the formatted results for each bar using [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md):

```
//@version=6
indicator("Repeating sequences demo", overlay = true)

//@variable The minimum number of fractional digits in the numeric strings.
int minPrecisionInput = input.int(2, "Min precision", 0, 16)
//@variable The maximum number of fractional digits in the numeric strings.
int maxPrecisionInput = input.int(8, "Max precision", 0, 16)

// Raise an error if the `maxPrecisionInput` is less than the `minPrecisionInput`.
if maxPrecisionInput < minPrecisionInput
    runtime.error("The 'Max precision' cannot be less than the 'Min precision.")

//@variable A string containing the `0` character repeated `minPrecisionInput` times.
var string requiredDigits = str.repeat("0", minPrecisionInput)
//@variable A string containing the `#` character repeated `maxPrecisionInput - minPrecisionInput` times.
var string extraDigits = str.repeat("#", maxPrecisionInput - minPrecisionInput)

//@variable A string representing a formatting pattern for numeric strings.
//          With default inputs, the value is `"0.00######"`, meaning two required digits and six nonzero extra digits.
var string formatPattern = "0." + requiredDigits + extraDigits

//@variable A formatting string that contains two placeholders for the `formatPattern` for numeric values.
var string formatString = str.format("OHLC4: '{'0,number,{0}'}', MA: '{'1,number,{0}'}'", formatPattern)

// Log the `formatString` value on the first bar.
if barstate.isfirst
    log.info(formatString)

// Draw a label to show the bar's formatted result.
label.new(bar_index, high, str.format(formatString, ohlc4, ta.sma(ohlc4, 20)), size = 18)
```
