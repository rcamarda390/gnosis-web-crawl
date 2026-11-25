---
title: "Times, dates, and sessions: How can I get bar’s trading date on symbols with an overnight session?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions: How can I get bar’s trading date on symbols with an overnight session?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-4.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions: How can I get bar’s trading date on symbols with an overnight session?.

## How can I get bar’s trading date on symbols with an overnight session?

Some symbols trade overnight, which means that today’s trading day actually started yesterday, or even several days ago. Many futures and Forex pairs trade overnight. Trading hours are defined by the exchange. On timeframes of one day and above, the chart visually adjusts the dates of these bars to ensure the date corresponds to the bar’s trading day; on intraday timeframes the date and time are shown as they are.

In Pine Script, the opening time of a bar is represented by the variable [time](https://www.tradingview.com/pine-script-reference/v6/#var_time), which also returns the date and time without adjustment. Variables that return date-related values, like [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth), [weekofyear](https://www.tradingview.com/pine-script-reference/v6/#var_weekofyear), etc., are calculated based on this opening time, which can lead to unexpected behavior on overnight symbols.

The example script below outputs the value of the built-in [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth) variable onto a chart as a label. The following screenshot shows the output of this script on two symbols: one stock and one Forex. We added a vertical line on the chart using the drawing tools to highlight the bar that represents May 22nd.

The stock symbol “NASDAQ:AAPL” displays on the upper chart. Its trading hours open and close within a single day with no overnight session. Therefore, the label displays the same day as the vertical line.

In contrast, on the lower chart, which displays the “FX:EURUSD” symbol, the label shows 21 on the bar marked May 22nd. This is because the trading for May 22 actually starts on May 21, at 17:00 in the exchange’s time zone, and the [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth) variable uses this time to determine the day of the month for this bar.

## How can I get bar’s trading date on symbols with an overnight session? (cont. 1)

```
//@version=6
indicator("Day number", overlay = true)
currTradingDay = dayofmonth
labelStr = "`time`: " + str.format_time(time, "dd MMM HH:mm 'ET'")
labelStr += "\n`dayofmonth`: " + str.tostring(currTradingDay)
label.new(bar_index, high, labelStr)
```

There is a way to avoid this issue. Each date-related variable like [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth) has a corresponding function with the same name, e.g., [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth). The function takes two parameters, time and timezone, which together allow you to specify the exact timestamp to convert to a date.

In addition, the [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) variable returns the timestamp of 00:00 UTC of the trading day the bar belongs to, regardless of the bar’s actual opening time. You can pass this timestamp to the [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth) function along with the "UTC" time zone to extract the date from the trading day of the bar, instead of its opening time. Below, we update our example script to use this method:

```
//@version=6
indicator("Day number", overlay = true)
currTradingDay = dayofmonth(time_tradingday, "UTC")
labelStr = "`time_tradingday`: " + str.format_time(time_tradingday, "dd MMM HH:mm 'UTC'", "UTC")
labelStr += "\n`dayofmonth(time_tradingday)`: " + str.tostring(currTradingDay)
label.new(bar_index, high, labelStr)
```

## How can I get bar’s trading date on symbols with an overnight session? (cont. 2)

Note that:
- Here, we add "UTC" as the time zone for the [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth) calculation, because [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) always returns the trading day as 00:00 in the UTC time zone. The variable returns 00:00 because its only purpose is to specify a year, month, and day, and its hour and minute components carry no specific meaning.
