---
title: "Time: Weekly and smaller units"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Weekly and smaller units."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-45.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-47.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Weekly and smaller units.

## Weekly and smaller units

Weeks and smaller time units (days, hours, minutes, seconds, and milliseconds) cover consistent blocks of time. These units have the following relationship:
- One week equals seven days.
- One day equals 24 hours.
- One hour equals 60 minutes.
- One minute equals 60 seconds.
- One second equals 1000 milliseconds.

Using this relationship, programmers can define the span of these units by the number of milliseconds they contain. For example, since every hour has 60 minutes, every minute has 60 seconds, and every second has 1000 milliseconds, the number of milliseconds per hour is 60 * 60 * 1000, which equals 3600000.

Programmers can use modular arithmetic based on the milliseconds in each unit to calculate the total number of weeks, days, and smaller spans covered by the difference between two [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). The process is as follows, starting from the largest time unit in the calculation:
1. Calculate the number of milliseconds in the time unit.
1. Divide the remaining millisecond difference by the calculated value and round down to the nearest whole number. The result represents the number of complete time units within the interval.
1. Use the remainder from the division as the new remaining millisecond difference.
1. Repeat steps 1-3 for each time unit in the calculation, in descending order based on size.

The following script implements this process in a custom formatTimeSpan() function. The function accepts two UNIX timestamps defining a start and end point, and its “bool” parameters control whether it calculates the number of weeks or smaller units covered by the time range. The function calculates the millisecond distance between the two timestamps. It then calculates the numbers of complete units covered by that distance and formats the results into a “string”.

## Weekly and smaller units (cont. 1)

The script calls formatTimeSpan() to express the difference between two separate [time input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) values in selected time units. It then displays the resulting “string” in a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) alongside [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representations of the start and end times:
