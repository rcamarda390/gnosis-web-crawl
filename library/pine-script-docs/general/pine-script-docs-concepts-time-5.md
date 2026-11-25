---
title: "Time: Time zone strings (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Time zone strings (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-6.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Time zone strings (cont. 1).

## Time zone strings (cont. 1)

The example below shows how time zone strings affect the returned values of calendar-based functions. This script uses three [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour) function calls to calculate “int” values representing the opening hour of each bar in the exchange time zone, UTC-0, and a user-specified UTC offset. It plots all three calculated hours in a separate pane for comparison:

```
//@version=6
indicator("Time zone strings in calendar functions demo")

//@variable An "int" representing the user-specified hourly offset from UTC.
int utcOffsetInput = input.int(defval = 4, title ="Timezone offset UTC (+/-)", minval = -12, maxval = 14)

//@variable A valid time zone string based on the `utcOffsetInput`, in UTC offset notation (e.g., "UTC-4").
string customOffset = "UTC" + (utcOffsetInput > 0 ? "+" : "") + str.tostring(utcOffsetInput)

//@variable The bar's opening hour in the exchange time zone (default). Equivalent to the `hour` variable.
int exchangeHour = hour(time)
//@variable The bar's opening hour in the "UTC-0" time zone.
int utcHour = hour(time, "UTC-0")
//@variable The bar's opening hour in the `customOffset` time zone.
int customOffsetHour = hour(time, customOffset)

// Plot the `exchangeHour`, `utcHour`, and `customOffsetHour` for comparison.
plot(exchangeHour,     "Exchange hour",      #E100FF5B,    8)
plot(utcHour,          "UTC-0 hour",         color.blue,   3)
plot(customOffsetHour, "Custom offset hour", color.orange, 3)
```

## Time zone strings (cont. 2)

Note that:
- The exchangeHour value is four or five hours behind the utcHour because the NASDAQ exchange is in the “America/New_York” time zone. This time zone has a UTC offset that changes during the year due to daylight saving time (DST). The script’s default customOffsetHour is consistently four hours ahead of the utcHour because its time zone is UTC+4.
- The call to the [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour) function without a specified timezone argument returns the same value that the [hour](https://www.tradingview.com/pine-script-reference/v6/#var_hour) variable holds because both represent the bar’s opening hour in the exchange time zone ([syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone)).

For functions that return [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) directly, such as [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp), the timezone parameter defines the time zone of the function’s calendar-based parameters, including session, year, month, day, hour, minute, and second. The parameter does not determine the time zone of the returned value, as UNIX timestamps are time zone-agnostic. See the [Testing for sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) and [timestamp()](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) sections to learn more.

## Time zone strings (cont. 3)

The following script calls the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function to calculate the UNIX timestamp of a specific date and time, and it draws a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) at the timestamp’s corresponding bar location. The user-selected timezone argument (timezoneInput) determines the time zone of the call’s calendar-based arguments. Consequently, the calculated timestamp varies with the timezoneInput value because identical local times in various time zones correspond to different amounts of time elapsed since the [UNIX Epoch](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md):
