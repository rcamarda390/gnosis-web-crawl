---
title: "Times, dates, and sessions: How can I get the week of the month?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions: How can I get the week of the month?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-15.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions: How can I get the week of the month?.

## How can I get the week of the month?

Counting the week of the month in which the current bar occurs is not always straightforward. Some symbols trade overnight, so the time of the bar open is technically the previous day to the bar close, and sometimes the previous week. Because [weekofyear](https://www.tradingview.com/pine-script-reference/v6/#var_weekofyear), [month](https://www.tradingview.com/pine-script-reference/v6/#var_month), and similar variables use [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) (the time of the bar open) in their calculations, they can give unexpected results. The following example script, which uses these variables, gives unexpected results on some symbols such as US futures charts. For example, it increments the number of weeks on a Tuesday if the first trading day of the month is a Monday.

```
// @version=6
indicator("Week of month demo 1")

bool isNewWeek = ta.change(weekofyear) != 0
bool isNewMonth = ta.change(month) != 0

var int weekCount = na
weekCount := timeframe.ismonthly ? na : isNewMonth ? 1 : isNewWeek ? weekCount + 1 : weekCount

plot(weekCount, "Week of month", chart.fg_color)
bgcolor(isNewWeek ? color.new(chart.fg_color, 90) : na)
bgcolor(isNewMonth ? color.new(color.lime, 80) : na)
```

The following amended script version uses the functions [weekofyear()](https://www.tradingview.com/pine-script-reference/v6/#fun_weekofyear) and [month()](https://www.tradingview.com/pine-script-reference/v6/#fun_month) instead of the equivalent variables, and evaluates the [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) variable, which, unlike [time](https://www.tradingview.com/pine-script-reference/v6/#var_time), returns the beginning time of the trading day that the bar belongs to. Using this variable, and fixing the time zone to “UTC”, avoids problems with sessions that span days.

## How can I get the week of the month? (cont. 1)

```
// @version=6
indicator("Week of month demo 2")

bool isNewWeek = ta.change(weekofyear(time_tradingday, "UTC")) != 0
bool isNewMonth = ta.change(month(time_tradingday, "UTC")) != 0

var int weekCount = na
weekCount := timeframe.ismonthly ? na : isNewMonth ? 1 : isNewWeek ? weekCount + 1 : weekCount

plot(weekCount, "Week of month", chart.fg_color)
bgcolor(isNewWeek ? color.new(chart.fg_color, 90) : na)
bgcolor(isNewMonth ? color.new(color.lime, 80) : na)
```

While the preceding examples are useful for understanding the difference between [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) and [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday), the simplest solution is to use the [timeframe.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.change) function, which detects changes in a given timeframe. We can rewrite the boolean conditions in our example script as follows:

```
bool isNewWeek = timeframe.change("1W")
bool isNewMonth = timeframe.change("1M")
```

Note that:
- All versions of the script reset the number of weeks at the beginning of the month, then increment the count each new week.
- These scripts do not plot anything on timeframes of one month or greater.
- In Pine V5 and below, scripts can assign values of type “float” and “int” to a boolean variable. A value of zero is equivalent to false, and any other value to true. In later versions of Pine, scripts can assign only boolean values to boolean variables. So in V5, this code works: bool isNewMonth = ta.change(month) but in later versions this equivalent code is needed: bool isNewMonth = ta.change(month) != 0.

[

Previous

#### Techniques](/pine-script-docs/faq/techniques)[

Next

#### Variables and operators](/pine-script-docs/faq/variables-and-operators)
