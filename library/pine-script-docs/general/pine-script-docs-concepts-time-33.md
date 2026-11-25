---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 16)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 16)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-34.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 16).

## ​time()​ and ​time_close()​ functions (cont. 16)

Note that:
- The script tracks high, low, and opening time values for each HTF period in [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) to determine the price ranges of the boxes. The arrays contain one element for each successive [change](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) in the value of time(tfInput). The script [searches](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) through the times array and finds the indices of the earliest elements that match the calculated HTF opening times, then uses the highs and lows array elements at those indices to set the top and bottom edges of the boxes.

In the image below, we applied the script to a chart with the “240” (4 hour) timeframe, using the default settings. The vertical line is at the last historical bar because the “Chart bar offset” input’s value is 0, and the blue box displays the HTF range that contains that chart bar. The purple box shows the range that is one HTF period before the blue box, because the “HTF offset” input’s value is 1:

If we change the chart bar offset to -4, the vertical line moves four bars forward on the chart. In the following image, that chart bar belongs to the next HTF period, not the current one. Therefore, the blue box now displays the expected time range of the future HTF bar. With the same HTF offset of 1, the purple box now shows the current HTF bar’s range, because its timestamps are always one HTF period behind those for the blue box:

If we increase the HTF offset to 3, the distance from the purple box to the blue box is three HTF periods, regardless of how we change the chart bar offset. In this image, the purple box now shows the range from two HTF bars before the current one, because our chart offset still refers to the upcoming HTF bar:

## Calendar-based functions

The [year()](https://www.tradingview.com/pine-script-reference/v6/#fun_year), [month()](https://www.tradingview.com/pine-script-reference/v6/#fun_month), [weekofyear()](https://www.tradingview.com/pine-script-reference/v6/#fun_weekofyear), [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth), [dayofweek()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofweek), [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour), [minute()](https://www.tradingview.com/pine-script-reference/v6/#fun_minute), and [second()](https://www.tradingview.com/pine-script-reference/v6/#fun_second) functions calculate calendar-based “int” values from a [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). Unlike the [calendar-based variables](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), which always hold exchange calendar values based on the current bar’s opening timestamp, these functions can return calendar values for any valid timestamp and express them in a chosen [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md).

Each of these calendar-based functions has the following two signatures:

```

functionName(time) → series int

functionName(time, timezone) → series int
```

Where:
- functionName is the function’s identifier.
- The time parameter accepts an “int” UNIX timestamp for which the function calculates a corresponding calendar value.
- The timezone parameter accepts a [time zone string](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) specifying the returned value’s time zone. If the timezone argument is not specified, the function uses the exchange time zone ([syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone)).

In contrast to the functions that return UNIX timestamps, a calendar-based function returns different “int” results for various time zones, as calendar values represent parts of a local time in a specific region.
