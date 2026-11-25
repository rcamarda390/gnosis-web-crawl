---
title: "Time: Monthly and larger units (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Monthly and larger units (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-49.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Monthly and larger units (cont. 3).

## Monthly and larger units (cont. 3)

Note that:
- The script determines the number of days in each month with the user-defined daysPerMonth() function. The function identifies whether a month has 28, 29, 30, or 31 days based on its month number and the year it belongs to. Its calculation accounts for leap years. A leap year occurs when the year is divisible by 4 or 400 but not by 100.
- Before the [while](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop, the function subtracts the number of days in a partial starting month from the initial day count, aligning the counters with the beginning of a new month. It re-adds the subtracted days after the loop to adjust the counters for partial months. It adjusts the month and year counters based on the days in the startMonth if the startDay is less than halfway through that month. Otherwise, it adjusts the values based on the days in the endMonth.

[

Previous

#### Strings](/pine-script-docs/concepts/strings)[

Next

#### Timeframes](/pine-script-docs/concepts/timeframes)

## On this page[

- Introduction](#introduction)[
- UNIX timestamps](#unix-timestamps)[
- Time zones](#time-zones)[
- Time zone strings](#time-zone-strings)[
- Time variables](#time-variables)[
- time and time_close variables](#time-and-time_close-variables)[
- time_tradingday](#time_tradingday)[
- timenow](#timenow)[
- Calendar-based variables](#calendar-based-variables)[
- last_bar_time](#last_bar_time)[
- Visible bar times](#visible-bar-times)[
- syminfo.timezone](#syminfotimezone)[
- Time functions](#time-functions)[
- time() and time_close() functions](#time-and-time_close-functions)[
- Testing for sessions](#testing-for-sessions)[
- Testing for changes in higher timeframes](#testing-for-changes-in-higher-timeframes)[
- Calculating timestamps at bar offsets](#calculating-timestamps-at-bar-offsets)[
- Calendar-based functions](#calendar-based-functions)[
- timestamp()](#timestamp)[
- Formatting dates and times](#formatting-dates-and-times)[
- Expressing time differences](#expressing-time-differences)[
- Weekly and smaller units](#weekly-and-smaller-units)[
- Monthly and larger units](#monthly-and-larger-units)
