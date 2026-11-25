---
title: "Time: Time variables (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Time variables (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-9.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Time variables (cont. 1).

## Time variables (cont. 1)

- The [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) and [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) variables hold UNIX timestamps representing the opening times of the leftmost and rightmost visible chart bars.
- The [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) variable holds a “string” value representing the [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) of the current symbol’s exchange in [IANA database notation](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). All time-related function overloads with a timezone parameter use this variable as the default argument.

## ​time​ and ​time_close​ variables

The [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) variable holds the [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) of the current bar’s opening time, and the [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) variable holds the UNIX timestamp of the bar’s closing time.

These timestamps are unique, time zone-agnostic “int” values, which programmers can use to anchor [drawing objects](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to specific bar times, calculate and inspect bar time differences, construct readable date/time strings with the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function, and more.

The script below displays bar opening and closing times in different ways. On each bar, it [formats](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) and [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) timestamps into strings containing the hour, minute, and second in the [exchange time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), and it draws [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) displaying the formatted strings at the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices. Additionally, the script displays strings containing the unformatted UNIX timestamps of the last chart bar within a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) in the bottom-right corner:
