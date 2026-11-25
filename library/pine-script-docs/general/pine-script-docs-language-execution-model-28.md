---
title: "Execution model: Time series (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Time series (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-29.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Time series (cont. 7).

## Time series (cont. 7)

For example, the script below retrieves a past value from the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series using the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) with an offset of 100 bars back on historical bars and 150 bars back on realtime bars. Because the script references data from 100 bars back during all [historical executions](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), the system sets the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) buffer’s size to include only 100 past values. Consequently, an error occurs when the script executes on the open realtime bar, because a historical offset of 150 is beyond the buffer’s limit:

```
//@version=6
indicator("Max bars back error demo", overlay = true)

// @variable The historical offset for retrieving past values from the `close` series.
//           If the bar is historical, the offset is 100. Otherwise, the offset is 150.
int offset = barstate.ishistory ? 100 : 150

// @variable The value of `close` from `offset` bars back.
//           This code causes a *runtime error* on a realtime bar. During all code executions on historical bars,
//           the script requires only the latest 100 past values of `close`, so the system sets the buffer size to
//           include only the past 100 values. The offset of 150 is thus *out of bounds*.
float pastClose = close[offset]

// Plot the `pastClose` series.
plot(pastClose, "Past `close`", chart.fg_color, 3)

// Highlight the background of all realtime bars in orange.
bgcolor(barstate.isrealtime ? color.new(color.orange, 70) : na, title = "Realtime highlight")
```

## Time series (cont. 8)

For cases like these, programmers can manually set the size of a historical buffer to ensure it contains a sufficient amount of data by doing any of the following:
- Modify the script to reference the maximum required number of bars back with the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator during its execution on the first bar.
- Call the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function to explicitly set the historical buffer size for a specific series.
- Include a max_bars_back argument in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement to set the initial size of all historical buffers.

NoticeThe larger the size of a historical buffer, the more memory resources it requires. A script with buffers that are too large can cause the [“Memory limits exceeded” error](https://www.tradingview.com/pine-script-docs/error-messages/#memory-limits-exceeded). Therefore, when manually setting the buffer size for a series, use the smallest possible size that accommodates all required historical references to that series.

Below, we modified the script by including the expression max_bars_back(close, 150), which sets the size of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) buffer to include 150 past values. With the appropriate buffer size manually defined, the script’s history-referencing operation no longer causes an error on realtime bars:
