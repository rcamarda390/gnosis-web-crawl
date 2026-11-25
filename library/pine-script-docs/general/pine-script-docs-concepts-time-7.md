---
title: "Time: Time zone strings (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Time zone strings (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-8.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Time zone strings (cont. 6).

## Time zone strings (cont. 6)

The following script demonstrates how UTC and IANA time zone strings can affect time calculations differently. It uses two calls to the [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour) function to calculate the hour from the current bar’s opening timestamp using "UTC-4" and "America/New_York" as timezone arguments. The script plots the results of both calls for comparison and colors the main pane’s background when the returned values do not match. Although these two [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour) calls may seem similar because UTC-4 is an observed UTC offset in New York, they do not always return the same results, as shown below:

```
//@version=6
indicator("UTC vs IANA time zone strings demo")

//@variable The hour of the current `time` in the "UTC-4" time zone.
//          This variable's value represents the hour in New York only during DST. It is one hour ahead otherwise.
int hourUTC = hour(time, "UTC-4")
//@variable The hour of the current `time` in the "America/New_York" time zone.
//          This form adjusts to UTC offset changes automatically, so the value always represents the hour in New York.
int hourIANA = hour(time, "America/New_York")

//@variable Is translucent blue when `hourUTC` does not equal `hourIANA`, `na` otherwise.
color bgColor = hourUTC != hourIANA ? color.rgb(33, 149, 243, 80) : na

// Plot the values of `hourUTC` and `hourIANA` for comparison.
plot(hourUTC,  "UTC-4",            color.blue,   linewidth = 6)
plot(hourIANA, "America/New_York", color.orange, linewidth = 3)
// Highlight the main chart pane with the `bgColor`.
bgcolor(bgColor, title = "Unequal result highlight", force_overlay = true)
```

## Time zone strings (cont. 7)

The plots in the chart above diverge periodically because New York observes daylight saving time, meaning its UTC offset changes at specific points in a year. During DST, New York’s local time follows UTC-4. Otherwise, it follows UTC-5. Because the script’s first [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour) call uses "UTC-4" as its timezone argument, it returns the correct hour in New York only during DST. In contrast, the call that uses the "America/New_York" time zone string adjusts its UTC offset automatically to return the correct hour in New York at any time of the year.

## Time variables

Pine Script has several built-in variables that provide scripts access to different forms of time information:
- The [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) and [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) variables hold [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representing the current bar’s opening and closing times, respectively.
- The [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) variable holds a UNIX timestamp representing the starting time of the last UTC calendar day in a session.
- The [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) variable holds a UNIX timestamp representing the current time when the script executes.
- The [year](https://www.tradingview.com/pine-script-reference/v6/#var_year), [month](https://www.tradingview.com/pine-script-reference/v6/#var_month), [weekofyear](https://www.tradingview.com/pine-script-reference/v6/#var_weekofyear), [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth), [dayofweek](https://www.tradingview.com/pine-script-reference/v6/#var_dayofweek), [hour](https://www.tradingview.com/pine-script-reference/v6/#var_hour), [minute](https://www.tradingview.com/pine-script-reference/v6/#var_minute), and [second](https://www.tradingview.com/pine-script-reference/v6/#var_second) variables reference calendar values based on the current bar’s opening time, expressed in the [exchange time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md).
- The [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) variable holds a UNIX timestamp representing the last available bar’s opening time.
