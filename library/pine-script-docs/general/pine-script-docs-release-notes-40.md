---
title: "Release notes: April 2021"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: April 2021."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-39.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-41.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: April 2021.

## April 2021

New math constants were added:
- math.pi - is a named constant for Archimedes' constant. It is equal to 3.1415926535897932.
- math.phi - is a named constant for the golden ratio. It is equal to 1.6180339887498948.
- math.rphi - is a named constant for the golden ratio conjugate. It is equal to 0.6180339887498948.
- math.e - is a named constant for Euler's number. It is equal to 2.7182818284590452.

New math functions were added:
- round(x, precision) - returns the value of x rounded to the nearest integer, with ties rounding up. If the precision parameter is used, returns a float value rounded to that number of decimal places.
- median(source, length) - returns the median of the series.
- mode(source, length) - returns the mode of the series. If there are several values with the same frequency, it returns the smallest value.
- range(source, length) - returns the difference between the min and max values in a series.
- todegrees(radians) - returns an approximately equivalent angle in degrees from an angle measured in radians.
- toradians(degrees) - returns an approximately equivalent angle in radians from an angle measured in degrees.
- random(min, max, seed) - returns a pseudorandom value. The function will generate a different sequence of values for each script execution. Using the same value for the optional seed argument will produce a repeatable sequence.

New functions were added:
- session.ismarket - returns true if the current bar is a part of the regular trading hours (i.e. market hours), false otherwise.
- session.ispremarket - returns true if the current bar is a part of the pre-market, false otherwise.
- session.ispostmarket - returns true if the current bar is a part of the post-market, false otherwise.
- str.format - converts the values to strings based on the specified formats. Accepts certain number modifiers: integer, currency, percent.

## March 2021

New assignment operators were added:
- += - addition assignment
- -= - subtraction assignment
- *= - multiplication assignment
- /= - division assignment
- %= - modulus assignment

New parameters for inputs customization were added:
- inline - combines all the input calls with the same inline value in one line.
- group - creates a header above all inputs that use the same group string value. The string is also used as the header text.
- tooltip - adds a tooltip icon to the Inputs menu. The tooltip string is shown when hovering over the tooltip icon.

New argument for fill function was added:
- fillgaps - controls whether fills continue on gaps when one of the plot calls returns an na value.

A new keyword was added:
- varip - is similar to the var keyword, but variables declared with varip retain their values between the updates of a real-time bar.

New functions were added:
- tonumber() - converts a string value into a float.
- time_close() - returns the UNIX timestamp of the close of the current bar, based on the resolution and session that is passed to the function.
- dividends() - requests dividends data for the specified symbol.
- earnings() - requests earnings data for the specified symbol.
- splits() - requests splits data for the specified symbol.

New arguments for the study() function were added:
- resolution_gaps - fills the gaps between values fetched from higher timeframes when using resolution.
- format.percent - formats the script output values as a percentage.

## February 2021

New variable was added:
- time_tradingday - the beginning time of the trading day the current bar belongs to.
