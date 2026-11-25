---
title: "Release notes: February 2020"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: February 2020."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-42.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-44.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: February 2020.

## February 2020

- New Pine Script indicator VWAP Anchored was added. Now you can specify the time period: Session, Month, Week, Year.
- Fixed a problem with calculating percentrank function. Now it can return a zero value, which did not happen before due to an incorrect calculation.
- The default transparency parameter for the plot(), plotshape(), and plotchar() functions is now 0%.
- For the functions plot(), plotshape(), plotchar(), plotbar(), plotcandle(), plotarrow(), you can set the display parameter, which controls the display of the plot. The following values can be assigned to it:
  - display.none - the plot is not displayed
  - display.all - the plot is displayed (Default)
- The textalign argument was added to the label.new function along with the label.set_textalign function. Using those, you can control the alignment of the label's text:

```
//@version=4
study("My Script", overlay = true)
var l = label.new(bar_index, high, text="Right\n aligned\n text", textalign=text.align_right)
label.set_xy(l, bar_index, high)

.. image:: images/ReleaseNotes-Label_text_align.png
```

## January 2020

New built-in variables were added:
- iii - Intraday Intensity Index
- wvad - Williams Variable Accumulation/Distribution
- wad - Williams Accumulation/Distribution
- obv - On Balance Volume
- pvt - Price-Volume Trend
- nvi - Negative Volume Index
- pvi - Positive Volume Index

New parameters were added for strategy.close():
- qty - the number of contracts/shares/lots/units to exit a trade with
- qty_percent - defines the percentage of entered contracts/shares/lots/units to exit a trade with
- comment - addtional notes on the order

New parameter was added for strategy.close_all:
- comment - additional notes on the order

## December 2019

-

Warning messages were added.

For example, if you don't specify exit parameters for strategy.exit - profit, limit, loss, stop or one of the following pairs: trail_offset and trail_price / trail_points - you will see a warning message in the console in the Pine Script editor.
-

Increased the maximum number of arguments in max, min, avg functions. Now you can use up to ten arguments in these functions.

## October 2019

- plotchar() function now supports most of the Unicode symbols:

```
//@version=4
study("My Script", overlay=true)
plotchar(open > close, char="🐻")

.. image:: images/ReleaseNotes-Bears_in_plotchar.png
```

- New bordercolor argument of the plotcandle() function allows you to change the color of candles' borders:

```
//@version=4
study("My Script")
plotcandle(open, high, low, close, title='Title', color = open < close ? color.green : color.red, wickcolor=color.black, bordercolor=color.orange)
```

- New variables added:
  - syminfo.description - returns a description of the current symbol
  - syminfo.currency - returns the currency code of the current symbol (EUR, USD, etc.)
  - syminfo.type - returns the type of the current symbol (stock, futures, index, etc.)

## September 2019

New parameters to the strategy function were added:
- process_orders_on_close allows the broker emulator to try to execute orders after calculating the strategy at the bar's close
- close_entries_rule allows to define the sequence used for closing positions

Some fixes were made:
- fill() function now works correctly with na as the color parameter value
- sign() function now calculates correctly for literals and constants

str.replace_all(source, target, replacement) function was added. It replaces each occurrence of a target string in the source string with a replacement string
