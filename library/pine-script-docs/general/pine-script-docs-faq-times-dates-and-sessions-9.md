---
title: "Times, dates, and sessions: How can I detect a specific date and time? (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions: How can I detect a specific date and time? (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-10.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions: How can I detect a specific date and time? (cont. 2).

## How can I detect a specific date and time? (cont. 2)

Note that:
- The script does not work on timeframes less than one minute, because the time input does not use seconds. The script could be extended to work on timeframes of one month and higher.
- We use confirm = true for the time input, which prompts the script user to select a date and time when the script first loads on the chart. The time selected in this way is always equal to the time of the selected bar’s open, but the user can change it in the “Settings” window.
- We use the built-in variables [year](https://www.tradingview.com/pine-script-reference/v6/#var_year), [month](https://www.tradingview.com/pine-script-reference/v6/#var_month), [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth), [hour](https://www.tradingview.com/pine-script-reference/v6/#var_hour), and [minute](https://www.tradingview.com/pine-script-reference/v6/#var_minute), which store the time of the current bar’s open.
- We use the built-in functions [year()](https://www.tradingview.com/pine-script-reference/v6/#fun_year), [month()](https://www.tradingview.com/pine-script-reference/v6/#fun_month), [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth), [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour), and [minute()](https://www.tradingview.com/pine-script-reference/v6/#fun_minute) to retrieve the time of the current bar’s close, and to evaluate the time that is input by the user.

## How can I know the date when the highest value was found?

To determine the date on which the highest value occurred, the following example script uses the [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) function to find the highest value within a certain lookback period, and the [ta.highestbars()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highestbars) function to find how many bars back this value occurred. If the highest point occurs on the current bar, the number of bars back, or offset, is zero. In our example script, when this condition is met, we update labels showing the time at the respective highest or lowest price.

```
//@version=6
indicator("Date of High/Low", overlay = true)

int lengthInput = input.int(20)

// Create labels. They do not display until the na values for the time and price are updated with new values.
var label hiLabel = label.new(na, na, "", color = na, textcolor = color.lime)
var label loLabel = label.new(na, na, "", color = na, textcolor = color.fuchsia)
// Find the highest and lowest values over the input lookback and the bars on which they occurred.
float hiValue  = ta.highest(lengthInput), float loValue  = ta.lowest(lengthInput)
float hiOffset = ta.highestbars(lengthInput), float loOffset = ta.lowestbars(lengthInput)

// If the high or low occur on the current bar, update the label and time variables.
if hiOffset == 0
    label.set_xy(hiLabel, bar_index, hiValue)
    label.set_text(hiLabel, str.format_time(time, "YYYY.MM.dd @ HH:mm:ss"))
if loOffset == 0
    label.set_xy(loLabel, bar_index, loValue)
    label.set_text(loLabel, str.format_time(time, "YYYY.MM.dd @ HH:mm:ss"))

// Plot the highest and lowest values.
plot(hiValue,            "High",              color.lime)
plot(loValue,            "Low",               color.fuchsia)
```

## How can I know the date when the highest value was found? (cont. 1)

Note that:
- We declare the high and low labels with [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) but supply [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values for the x and y coordinates, so that the labels do not appear until these parameters are defined.
- When the bar offset functions return zero, we modify the respective label to display the bar time.
- The script plots the highest and lowest level for visual reference.
