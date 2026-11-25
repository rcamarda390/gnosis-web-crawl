---
title: "Time: Calendar-based functions (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Calendar-based functions (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-36.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Calendar-based functions (cont. 3).

## Calendar-based functions (cont. 3)

Note that:
- The [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call treats its argument as a UTC calendar date because its dateString argument does not specify time zone information. However, the [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth) call calculates the day in the exchange time zone. Our example symbol’s exchange time zone is “America/New_York” (UTC-4/-5). Therefore, the returned value on this chart is 28 instead of 29.
- The script highlights any bar on our chart that opens on the 28th day of any month instead of only a specific bar because the [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth) function’s returned value does not represent a specific point in time on its own.
- This script highlights the bars that open on the day of the month calculated from the timestamp. However, some months on our chart have no trading activity on that day. For example, the script does not highlight when the July 28, 2024 occurs on our chart because NASDAQ is closed on Sundays.

## Calendar-based functions (cont. 4)

Similar to [calendar-based variables](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), these functions are also helpful when testing for dates/times and detecting calendar changes on the chart. The example below uses the [year()](https://www.tradingview.com/pine-script-reference/v6/#fun_year), [month()](https://www.tradingview.com/pine-script-reference/v6/#fun_month), [weekofyear()](https://www.tradingview.com/pine-script-reference/v6/#fun_weekofyear), and [dayofweek()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofweek) functions on the [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) timestamp to create conditions that test if the current bar is the first bar that closes in a new year, quarter, month, week, and day. The script [plots shapes](https://www.tradingview.com/pine-script-docs/concepts/text-and-shapes/#plotshape), draws [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), and uses [background colors](https://www.tradingview.com/pine-script-docs/concepts/backgrounds/) to visualize the conditions on the chart:
