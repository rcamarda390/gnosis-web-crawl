---
title: "Release notes: September 2020 (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: September 2020 (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-41.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-43.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: September 2020 (cont. 1).

## September 2020 (cont. 1)

The following functions now accept a series length parameter. Learn more about this feature in our [blog](https://www.tradingview.com/blog/en/pine-functions-support-dynamic-length-arguments-20554/):
- [alma()](https://www.tradingview.com/pine-script-reference/v4/#fun_alma)
- [change()](https://www.tradingview.com/pine-script-reference/v4/#fun_change)
- [highest()](https://www.tradingview.com/pine-script-reference/v4/#fun_highest)
- [highestbars()](https://www.tradingview.com/pine-script-reference/v4/#fun_highestbars)
- [linreg()](https://www.tradingview.com/pine-script-reference/v4/#fun_linreg)
- [lowest()](https://www.tradingview.com/pine-script-reference/v4/#fun_lowest)
- [lowestbars()](https://www.tradingview.com/pine-script-reference/v4/#fun_lowestbars)
- [mom()](https://www.tradingview.com/pine-script-reference/v4/#fun_mom)
- [sma()](https://www.tradingview.com/pine-script-reference/v4/#fun_sma)
- [sum()](https://www.tradingview.com/pine-script-reference/v4/#fun_sum)
- [vwma()](https://www.tradingview.com/pine-script-reference/v4/#fun_vwma)
- [wma()](https://www.tradingview.com/pine-script-reference/v4/#fun_wma)

```
//@version=4
study("My Script", overlay = true)
length = input(10, "Length", input.integer, minval = 1, maxval = 100)
avgBar = avg(highestbars(length), lowestbars(length))
float dynLen = nz(abs(avgBar) + 1, length)
dynSma = sma(close, int(dynLen))
plot(dynSma)
```

## August 2020

- Optimized script compilation time. Scripts now compile 1.5 to 2 times faster.

## July 2020

- Minor bug fixes and improvements.

## June 2020

- New resolution parameter was added to the study function. Now you can add MTF functionality to scripts and decide the timeframe you want the indicator to run on.

Please note that you need to reapply the indicator in order for the [resolution] parameter to appear.
- The tooltip argument was added to the label.new function along with the label.set_tooltip function:

```
//@version=4
study("My Script", overlay=true)
var l=label.new(bar_index, close, yloc=yloc.abovebar, text="Label")
label.set_x(l,bar_index)
label.set_tooltip(l, "Label Tooltip")
```

- Added an ability to create [alerts on strategies](https://www.tradingview.com/support/solutions/43000481368).
- A new function [line.get_price()](https://www.tradingview.com/pine-script-reference/v4/#fun_line.get_price) can be used to determine the price level at which the line is located on a certain bar.
- New [label styles](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) allow you to position the label pointer in any direction.

- Find and Replace was added to Pine Editor. To use this, press CTRL+F (find) or CTRL+H (find and replace).

- timezone argument was added for time functions. Now you can specify timezone for second, minute, hour, year, month, dayofmonth, dayofweek functions:

```
//@version=4
study("My Script")
plot(hour(1591012800000, "GMT+1"))
```

- syminfo.basecurrency variable was added. Returns the base currency code of the current symbol. For EURUSD symbol returns EUR.

## May 2020

- else if statement was added
- The behavior of security() function has changed: the expression parameter can be series or tuple.

## April 2020

New function was added:
- quandl() - request quandl data for a symbol

## March 2020

New function was added:
- financial() - request financial data for a symbol

New functions for common indicators were added:
- cmo() - Chande Momentum Oscillator
- mfi() - Money Flow Index
- bb() - Bollinger Bands
- bbw() - Bollinger Bands Width
- kc() - Keltner Channels
- kcw() - Keltner Channels Width
- dmi() - DMI/ADX
- wpr() - Williams % R
- hma() - Hull Moving Average
- supertrend() - SuperTrend

Added a detailed description of all the fields in the [Strategy Tester Report](https://www.tradingview.com/support/folders/43000587044-i-d-like-to-know-more-about-values-in-the-strategy-tester-report/).
