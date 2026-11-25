---
title: "Times, dates, and sessions: How can I plot a value starting n months or years back?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions: How can I plot a value starting n months or years back?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-5.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions: How can I plot a value starting n months or years back?.

## How can I plot a value starting n months or years back?

The [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function can accept negative argument values and convert them to accurate dates. For instance, a negative month value deducts the corresponding number of months from the outcome.

Our example script calculates the date three months prior to the current time, using the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function to create a timestamp that is the configured amount of time prior to the time now, as measured using [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow). As the script executes on each bar, it compares the bar [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) with the previously calculated timestamp. When the time of a bar matches our specified target date, we assign the high of that bar as our value to plot and color the background red for demonstration.

```
//@version=6
indicator("Plot value starting n months/years back", overlay = true)
int  monthsBackInput  = input.int(3, minval = 0)
int  yearsBackInput   = input.int(0, minval = 0)
bool calcFromNowInput = input(false, "Calculate from current date/time instead of first of the month")

bool isTargetDate = time >= timestamp(
  year(timenow)  - yearsBackInput,
  month(timenow) - monthsBackInput,
  calcFromNowInput ? dayofmonth(timenow) : 1,
  calcFromNowInput ? hour(timenow)       : 0,
  calcFromNowInput ? minute(timenow)     : 0,
  calcFromNowInput ? second(timenow)     : 0)
bool isBeginMonth = not isTargetDate[1] and isTargetDate
var float valueToPlot = na
if isBeginMonth
    valueToPlot := high
plot(valueToPlot)
bgcolor(isBeginMonth ? color.new(color.red, 80) : na)
```

## How can I track highs and lows for a specific timeframe?

The following example script tracks the high and low values of a timeframe that the user selects. Our script avoids using [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls, which are resource-intensive.

```
//@version=6
indicator("Periodic high/low example", overlay = true)

// Inputs
bool   showHiInput = input.bool(true,      "Show highs")
bool   showLoInput = input.bool(true,      "Show lows")
string periodInput = input.timeframe("1D", "Period after which high/low is reset")

// Declare with `var` to retain values bar to bar.
var float hi = na
var float lo = na

// When a new period begins, reset hi/lo; otherwise, trail them.
bool  isNewPeriod = timeframe.change(periodInput)
hi := isNewPeriod ? high : math.max(high, hi)
lo := isNewPeriod ? low : math.min(low, lo)

// Plot the hi, lo, and an invisible mid value for area fill.
p1 = plot(hi, "Highs", isNewPeriod ? na : color.new(color.lime,    60), display = showHiInput ? display.all : display.none)
p2 = plot(lo, "Lows",  isNewPeriod ? na : color.new(color.fuchsia, 60), display = showLoInput ? display.all : display.none)
p3 = plot(hl2, editable = false, display = display.none)

// Create fills between the current mid price and the highest and lowest price.
fill(p1, p3, color = isNewPeriod ? na : color.new(color.lime,    90))
fill(p2, p3, color = isNewPeriod ? na : color.new(color.fuchsia, 90))

bgcolor(isNewPeriod ? color.new(color.gray, 90) : na)  // Highlight the background when a new period begins.
```

## How can I track highs and lows for a specific timeframe? (cont. 1)

Note that:
- We detect the beginning of a new timeframe by passing the period input to the [timeframe.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.change) function.
- The script resets the hi and lo variables at the beginning of a new timeframe and then trails hi up and lo down.
- We change the color of plots to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) every time a new timeframe begins, to visually distinguish between periods.
