---
title: "Time: ​timenow​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​timenow​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-16.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​timenow​.

## ​timenow​

The [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) variable holds a [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representing the script’s current time. Unlike the values of other variables that hold UNIX timestamps, the values in the [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) series correspond to times when the script executes, not the times of specific bars or trading days.

A Pine script executes only once per historical bar, and all historical executions occur when the script first loads on the chart. As such, the [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) value is relatively consistent on historical bars, with only occasional millisecond changes across the series. In contrast, on realtime bars, a script executes once for each new update in the data feed, which can happen several times per bar. With each new execution, the [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) value updates on the latest bar to represent the current time.

NoteBecause [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) updates only after script executions, its value does not always correspond to the continuous time displayed below the chart. When no new updates are available in the realtime data feed, a script on the chart remains idle, in which case the variable’s timestamp does not change.

This variable is most useful on realtime bars, where programmers can apply it to track the times of the latest script executions, count the time elapsed within open bars, control drawings based on bar updates, and more.

## ​timenow​ (cont. 1)

The script below inspects the value of [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) on the latest chart bars and uses it to analyze realtime bar updates. When the script first reaches the last chart bar, it declares three variables with the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword to hold the latest [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) value, the total time elapsed between the bar’s updates, and the total number of updates. It uses these values to calculate the average number of milliseconds between updates, which it displays in a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) along with the current execution’s timestamp, a [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) time and date in the [exchange time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), and the current number of bar updates:
