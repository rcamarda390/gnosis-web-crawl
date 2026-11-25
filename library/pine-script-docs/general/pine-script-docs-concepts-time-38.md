---
title: "Time: ​timestamp()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​timestamp()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-37.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-39.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​timestamp()​ (cont. 2).

## ​timestamp()​ (cont. 2)

The following script compares the results of four different [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) calls that evaluate the date 2021-01-01 in different time zones. The first [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call does not specify time zone information in its dateString argument, so it treats the value as a UTC calendar date. The fourth call also evaluates the calendar date in UTC because it includes "UTC0" as the timezone argument. The second [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call uses the first signature listed above, meaning it uses the exchange time zone, and the third call uses the second signature with "America/New_York" as the timezone argument.

The script draws a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) with rows displaying each [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call, its assigned variable, the calculated UNIX timestamp, and a [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representation of the time. As we see on the “NASDAQ:MSFT” chart below, the first and fourth table rows show different timestamps than the second and third, leading to different formatted strings in the last column:
