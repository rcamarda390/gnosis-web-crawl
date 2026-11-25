---
title: "FAQ: Get a 5-days high"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/general
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use FAQ: Get a 5-days high."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-general.md
---

# FAQ

> Source: https://www.tradingview.com/pine-script-docs/faq/general · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use FAQ: Get a 5-days high.

## Get a 5-days high

Lookback 5 days from the current bar, find the highest bar, plot a star character at that price level above the current bar

```
//@version=6
indicator("High of last 5 days", overlay = true)

// Milliseconds in 5 days: millisecs * secs * mins * hours * days
MS_IN_5DAYS = 1000 * 60 * 60 * 24 * 5

// The range check begins 5 days from the current time.
leftBorder = timenow - time < MS_IN_5DAYS
// The range ends on the last bar of the chart.
rightBorder = barstate.islast

// ————— Keep track of highest `high` during the range.
// Intialize `maxHi` with `var` on bar zero only.
// This way, its value is preserved, bar to bar.
var float maxHi = na
if leftBorder
    if not leftBorder[1]
        // Range's first bar.
        maxHi := high
    else if not rightBorder
        // On other bars in the range, track highest `high`.
        maxHi := math.max(maxHi, high)

// Plot level of the highest `high` on the last bar.
plotchar(rightBorder ? maxHi : na, "Level", "—", location.absolute, size = size.normal)
// When in range, color the background.
bgcolor(leftBorder and not rightBorder ? color.new(color.aqua, 70) : na)
```

## Count bars in a dataset

Get a count of all the bars in the loaded dataset. Might be useful for calculating flexible lookback periods based on number of bars.

```
//@version=6
indicator("Bar Count", overlay = true, scale = scale.none)
plot(bar_index + 1, style = plot.style_histogram)
```

## Enumerate bars in a day

```
//@version=6
indicator("My Script", overlay = true, scale = scale.none)

isNewDay() =>
    d = dayofweek
    na(d[1]) or d != d[1]

plot(ta.barssince(isNewDay()), style = plot.style_cross)
```

## Find the highest and lowest values for the entire dataset

```
//@version=6
indicator("", "", true)

allTimetHi(source) =>
    var atHi = source
    atHi := math.max(atHi, source)

allTimetLo(source) =>
    var atLo = source
    atLo := math.min(atLo, source)

plot(allTimetHi(close), "ATH", color.green)
plot(allTimetLo(close), "ATL", color.red)
```

## Query the last non-na value

You can use the script below to avoid gaps in a series:

```
//@version=6
indicator("")
series = close >= open ? close : na
vw = fixnan(series)
plot(series, style = plot.style_linebr, color = color.red)  // series has na values
plot(vw)  // all na values are replaced with the last non-empty value
```

[

Previous

#### Limitations](/pine-script-docs/writing/limitations)[

Next

#### Alerts](/pine-script-docs/faq/alerts)

## On this page[

- Get real OHLC price on a Heikin Ashi chart](#get-real-ohlc-price-on-a-heikin-ashi-chart)[
- Get non-standard OHLC values on a standard chart](#get-non-standard-ohlc-values-on-a-standard-chart)[
- Plot arrows on the chart](#plot-arrows-on-the-chart)[
- Plot a dynamic horizontal line](#plot-a-dynamic-horizontal-line)[
- Plot a vertical line on condition](#plot-a-vertical-line-on-condition)[
- Access the previous value](#access-the-previous-value)[
- Get a 5-days high](#get-a-5-days-high)[
- Count bars in a dataset](#count-bars-in-a-dataset)[
- Enumerate bars in a day](#enumerate-bars-in-a-day)[
- Find the highest and lowest values for the entire dataset](#find-the-highest-and-lowest-values-for-the-entire-dataset)[
- Query the last non-na value](#query-the-last-non-na-value)
