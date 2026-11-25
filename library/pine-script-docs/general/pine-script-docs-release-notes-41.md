---
title: "Release notes: January 2021"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: January 2021."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-40.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-42.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: January 2021.

## January 2021

The following functions now accept a series length parameter:
- [bb()](https://www.tradingview.com/pine-script-reference/v4/#fun_bb)
- [bbw()](https://www.tradingview.com/pine-script-reference/v4/#fun_bbw)
- [cci()](https://www.tradingview.com/pine-script-reference/v4/#fun_cci)
- [cmo()](https://www.tradingview.com/pine-script-reference/v4/#fun_cmo)
- [cog()](https://www.tradingview.com/pine-script-reference/v4/#fun_cog)
- [correlation()](https://www.tradingview.com/pine-script-reference/v4/#fun_correlation)
- [dev()](https://www.tradingview.com/pine-script-reference/v4/#fun_dev)
- [falling()](https://www.tradingview.com/pine-script-reference/v4/#fun_falling)
- [mfi()](https://www.tradingview.com/pine-script-reference/v4/#fun_mfi)
- [percentile_linear_interpolation()](https://www.tradingview.com/pine-script-reference/v4/#fun_percentile_linear_interpolation)
- [percentile_nearest_rank()](https://www.tradingview.com/pine-script-reference/v4/#fun_percentile_nearest_rank)
- [percentrank()](https://www.tradingview.com/pine-script-reference/v4/#fun_percentrank)
- [rising()](https://www.tradingview.com/pine-script-reference/v4/#fun_rising)
- [roc()](https://www.tradingview.com/pine-script-reference/v4/#fun_roc)
- [stdev()](https://www.tradingview.com/pine-script-reference/v4/#fun_stdev)
- [stoch()](https://www.tradingview.com/pine-script-reference/v4/#fun_stoch)
- [variance()](https://www.tradingview.com/pine-script-reference/v4/#fun_variance)
- [wpr()](https://www.tradingview.com/pine-script-reference/v4/#fun_wpr)

A new type of alerts was added - script alerts. More information can be found in our [Help Center](https://www.tradingview.com/support/solutions/43000597494/).

## December 2020

New array types were added:
- array.new_line()
- array.new_label()
- array.new_string()

New functions were added:
- str.length() - returns number of chars in source string.
- array.join() - concatenates all of the elements in the array into a string and separates these elements with the specified separator.
- str.split() - splits a string at a given substring separator.

## November 2020

- New max_labels_count and max_lines_count parameters were added to the study and strategy functions. Now you can manage the number of lines and labels by setting values for these parameters from 1 to 500.

New function was added:
- array.range() - return the difference between the min and max values in the array.

## October 2020

The behavior of rising() and falling() functions have changed. For example, rising(close,3) is now calculated as following:

```
close[0] > close[1] and close[1] > close[2] and close[2] > close[3]
```

## September 2020

Added support for input.color to the input() function. Now you can provide script users with color selection through the script's “Settings/Inputs” tab with the same color widget used throughout the TradingView user interface. Learn more about this feature in our [blog](https://www.tradingview.com/blog/en/create-color-inputs-in-pine-20751/)

```
//@version=4
study("My Script", overlay = true)
color c_labelColor = input(color.green, "Main Color", input.color)
var l = label.new(bar_index, close, yloc = yloc.abovebar, text = "Colored label")
label.set_x(l, bar_index)
label.set_color(l, c_labelColor)
```

Added support for arrays and functions for working with them. You can now use the powerful new array feature to build custom datasets. See our [User Manual page on arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and our [blog](https://www.tradingview.com/blog/en/arrays-are-now-available-in-pine-script-20052/)

```
//@version=4
study("My Script")
a = array.new_float(0)
for i = 0 to 5
    array.push(a, close[i] - open[i])
plot(array.get(a, 4))
```
