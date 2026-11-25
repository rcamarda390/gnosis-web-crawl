---
title: "Time: Weekly and smaller units (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Weekly and smaller units (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-47.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-49.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Weekly and smaller units (cont. 3).

## Weekly and smaller units (cont. 3)

Note that:
- The [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) uses [math.floor()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.floor) to round each divided result down to the nearest “int” value to get the number of complete units in the interval. After division, it uses the modulo assignment operator ([%=](https://www.tradingview.com/pine-script-reference/v6/#op_%25=)) to get the remainder and assign that value to the timeDifference variable. This process repeats for each selected unit.

The image above shows the calculated time difference in mixed time units. By toggling the “bool” inputs, users can also isolate specific units in the calculation. For example, this image shows the result after enabling only the “Milliseconds” input:

## Monthly and larger units

Unlike weeks and smaller units, months and larger units vary in length based on calendar rules. For example, a month can contain 28, 29, 30, or 31 days, and a year can contain 365 or 366 days.

Some programmers prefer to use the modular arithmetic outlined in the [previous section](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), with approximate lengths for these irregular units, to calculate large-unit durations between [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). With this process, programmers usually define the units in either of the following ways:
- Using common lengths, e.g., a common year equals 365 days, and a common month equals 30 days.
- Using the average lengths, e.g., an average year equals 365.25 days, and an average month equals 30.4375 days.

Calculations involving approximate units produce rough estimates of the elapsed time. Such estimates are often practical when expressing relatively short durations. However, their precision diminishes with the size of the difference, drifting further away from the actual time elapsed.

Therefore, expressing time differences in monthly and larger units with precision requires a different calculation than the process outlined above. For a more precise estimate of months, years, and larger units elapsed, the calculations should use the actual span of each individual unit rather than approximations, meaning it must account for leap years and variations in month sizes.

The advanced example below contains a custom formatTimeDifference() function that calculates the years and months, in addition to days and smaller units, elapsed between two UNIX timestamps.

## Monthly and larger units (cont. 1)

The function uses the process outlined in the [previous section](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) to calculate the daily and smaller units within the interval. For the monthly and yearly units, which have irregular lengths, the function uses a [while](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop to iterate across calendar months. On each iteration, it increments monthly and yearly counters and subtracts the number of days in the added month from the day counter. After the loop ends, the function adjusts the year, month, and day counters to account for partial months elapsed between the timestamps. Finally, it uses the counters in a [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) call to create a formatted “string” containing the calculated values.

The script calls this formatTimeDifference() function to calculate the years, months, days, hours, minutes, seconds, and milliseconds elapsed between two separate [time input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) values and displays the result in a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label):
