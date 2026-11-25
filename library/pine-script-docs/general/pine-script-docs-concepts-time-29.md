---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 9)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 9)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-30.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 9).

## ​time()​ and ​time_close()​ functions (cont. 9)

The timeframe parameter of the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions specifies the timeframe of the bars in the calculation, allowing scripts to retrieve opening/closing [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) from higher timeframes than the current chart’s timeframe without requiring request.*() function calls.

Programmers can use the opening/closing timestamps from higher-timeframe (HTF) bars to detect timeframe changes. One common approach is to call [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) or [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) with a consistent timeframe argument across all executions on a time-based chart and measure the one-bar change in the returned value with the [ta.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.change) function. The result is a nonzero value only when an HTF bar opens. One can also check whether the data has a time gap at that point by comparing the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) value to the previous bar’s [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) value. A gap is present when the opening timestamp on the current bar is greater than the closing timestamp on the previous bar.

## ​time()​ and ​time_close()​ functions (cont. 10)

The script below uses the call time("1M") to get the opening UNIX timestamp of the current bar on the “1M” timeframe, then assigns the result to the currMonthlyOpenTime variable. It detects when bars on that timeframe open by checking when the one-bar change in the currMonthlyOpenTime value is above zero. On each occurrence of the condition, the script detects whether the HTF bar opened after a gap by checking if the new opening timestamp is greater than the “1M” closing timestamp from the previous chart bar (time_close("1M")[1]).

The script draws [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) containing [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) “1M” opening times to indicate the chart bars that mark the start of monthly bars. If a monthly bar opens without a gap from the previous closing time, the script draws a blue label. If a monthly bar starts after a gap, it draws a red label. Additionally, if the “1M” opening time does not match the opening time of the chart bar, the script displays that bar’s formatted time in the label for comparison:
