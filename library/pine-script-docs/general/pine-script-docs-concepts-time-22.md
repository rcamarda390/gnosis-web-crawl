---
title: "Time: Visible bar times (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Visible bar times (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-23.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Visible bar times (cont. 2).

## Visible bar times (cont. 2)

Note that:
- The [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) and [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) values are consistent across all executions, which allows the script to identify the visible bars’ timestamps on the first bar and check when the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) value equals them. The script restarts on any chart window changes, updating the variables’ series to reference the new timestamps on every bar.
- The [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function uses ISO 8601 format by default when the call does not include a format argument because it is the international standard for expressing dates and times. See the [Formatting dates and times](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section to learn more about time string formats.

## ​syminfo.timezone​

The [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) variable holds a [time zone string](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representing the current symbol’s exchange time zone. The “string” value expresses the time zone as an IANA identifier (e.g., "America/New_York"). The overloads of [time functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) that include a timezone parameter use [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) as the default argument.

Because this variable is the default timezone argument for all applicable time function overloads, it is unnecessary to use as an explicit argument, except for stylistic purposes. However, programmers can use the variable in other ways, such as:
- Displaying the “string” in [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) or [drawings](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to inspect the exchange time zone’s IANA identifier.
- Comparing the value to other time zone strings to create time zone-based conditional logic.
- Requesting the exchange time zones of other symbols with request.*() function calls.

The following script uses the [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) variable to retrieve the [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) of its latest execution. It [formats](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) the timestamp into date-time strings expressed in the main symbol’s exchange time zone and a requested symbol’s exchange time zone, which it displays along with the IANA identifiers in a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the last chart bar:
