---
title: "Chart information: Chart timeframe (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Chart timeframe (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-6.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Chart timeframe (cont. 3).

## Chart timeframe (cont. 3)

```
//@version=6
indicator("`timeframe.period` demo", overlay = true, behind_chart = false)

//@variable The previous bar's closing UNIX timestamp.
int prevCloseTime = time_close(timeframe = timeframe.period, timeframe_bars_back = 1)
//@variable The current bar's opening UNIX timestamp.
int currOpenTime = time(timeframe = timeframe.period)

//@variable The number of seconds elapsed between the `prevCloseTime` and `currOpenTime` timestamps.
int timeDiff = (currOpenTime - prevCloseTime) / 1000
//@variable The approximate span of the time difference in bars.
int gapBarLength = int(timeDiff / timeframe.in_seconds(timeframe.period))
//@variable Is `true` if the difference is greater than zero.
bool hasGap = timeDiff > 0
//@variable The number of bars since the `hasGap` value was last `true`.
int barsSinceLastGap = ta.barssince(hasGap)

// If a time gap occurs, display the gap in minutes, the current timeframe, and the bars since the previous gap
// in a label at the current bar's high.
if hasGap
    label.new(
        bar_index, high,
        text = str.format(
            "{0}-minute gap (~{1} bars) on ''{2}'' timeframe\nBars since previous gap: {3}",
            timeDiff / 60, gapBarLength, timeframe.period, barsSinceLastGap[1] + 1
        )
    )

```

Note that:
- Programmers can also use an empty string ("") as a timeframe argument to specify the same timeframe as [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period). For instance, our example script yields the same results if we use "" instead of the variable in the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time), [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close), and [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) calls.

## Chart timeframe (cont. 4)

Scripts can use the [timeframe.multiplier](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.multiplier) variable to retrieve a “simple int” value representing the multiplier of the timeframe referenced by [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period). For example, if the timeframe is “2D”, the [timeframe.multiplier](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.multiplier) value is 2. If the timeframe is “30S”, the variable’s value is 30.
