---
title: "Times, dates, and sessions: How can I find out how many days are in the current month?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions: How can I find out how many days are in the current month?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-3.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions: How can I find out how many days are in the current month?.

## How can I find out how many days are in the current month?

The following example script calculates the number of days in the current month, including adjustments for leap years. By default, the daysPerMonth() function uses the current year and month, but any year or month number can be passed as arguments:

```
//@version=6
indicator("Days in month")

// @function                Calculates the number of days in a specified month, accounting for leap years.
// @param yearNumber        (int) The year of the `monthNumber` month. Optional. Default is the current year.
// @param monthNumber       (int, optional) The month for which to find the number of days. Optional. Default is the current month.
// @returns                 (int) The number of days in the `monthNumber` month of the `yearNumber` year.
daysPerMonth(int yearNumber = year, int monthNumber = month) =>
    bool leapYear = (yearNumber % 4 == 0 and yearNumber % 100 != 0) or (yearNumber % 400 == 0)
    int result = switch
        monthNumber == 2 => leapYear ? 29 : 28
        =>                  31 - (monthNumber - 1) % 7 % 2

plot(daysPerMonth())
```

## How can I detect the chart’s last day?

Scripts can detect the last day on a chart in different ways. However, because the [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) and [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) variables constantly update to mirror the time of the newest bar, each subsequent realtime bar is also interpreted as if it is the chart’s last day.

## Using ​timeframe.change​

This example script checks for all of these conditions:
- The daily timeframe begins a new day.
- The difference between the time of the last chart bar (retrieved using [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time)) and the current bar’s time (from [time](https://www.tradingview.com/pine-script-reference/v6/#var_time)) is less than the time in one day.

The script colors the background red on the last day.

```
//@version=6
indicator("Last day example", overlay = true)
var bool isLastDay = false
if timeframe.change("1D") and last_bar_time - time < timeframe.in_seconds("1D") * 1000
    isLastDay := true
bgcolor(isLastDay ? color.new(color.red, 90) : na)
```

## Using ​timenow​

This script uses the [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) variable to retrieve the current time – not the time of the bar on which the script is executing, but the time of the latest chart update. We pass this time as input to the built-in functions [year()](https://www.tradingview.com/pine-script-reference/v6/#fun_year), [month()](https://www.tradingview.com/pine-script-reference/v6/#fun_month), and [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth) to calculate the year, month, and day of the month for that time. We compare these calculated values with the built-in variables [year](https://www.tradingview.com/pine-script-reference/v6/#var_year), [month](https://www.tradingview.com/pine-script-reference/v6/#var_month), and [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth), which store the year, month, and day of the month of the current chart bar. When the year, day and month of the latest chart update match the values of the current bar, then the script is executing on bars from the most recent day.

```
//@version=6
indicator("Detect today", overlay = true)
isToday() =>
    int currentYear  = year(timenow)
    int currentMonth = month(timenow)
    int currentDay   = dayofmonth(timenow)
    bool result = year == currentYear and month == currentMonth and dayofmonth == currentDay
bgcolor(isToday() ? color.new(color.red, 90) : na)
```
