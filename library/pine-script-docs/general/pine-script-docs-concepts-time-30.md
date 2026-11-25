---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 11)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 11)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-31.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 11).

## ​time()​ and ​time_close()​ functions (cont. 11)

```
//@version=6
indicator("Detecting changes in higher timeframes demo", overlay = true)

//@variable The opening UNIX timestamp of the current bar on the "1M" timeframe.
int currMonthlyOpenTime = time("1M")
//@variable The closing timestamp on the "1M" timeframe as of the previous chart bar.
int prevMonthlyCloseTime = time_close("1M")[1]

//@variable Is `true` when the opening time on the "1M" timeframe changes, indicating a new monthly bar.
bool isNewTf = ta.change(currMonthlyOpenTime) > 0

if isNewTf
    // Initialize variables for the `text` and `color` properties of the label drawing.
    string lblText  = "New '1M' opening time:\n" + str.format_time(currMonthlyOpenTime)
    color  lblColor = color.blue

    //@variable Is `true` when the `currMonthlyOpenTime` exceeds the `prevMonthlyCloseTime`, indicating a time gap.
    bool hasGap = currMonthlyOpenTime > prevMonthlyCloseTime

    // Modify the `lblText` and `lblColor` based on the `hasGap` value.
    if hasGap
        lblText := "Gap from previous '1M' close.\n\n" + lblText
        lblColor := color.red
    // Include the formatted `time` value if the `currMonthlyOpenTime` is before the first available chart bar's `time`.
    if time > currMonthlyOpenTime
        lblText += "\nFirst chart bar has a later time:\n" + str.format_time(time)

    // Draw a `lblColor` label anchored to the `time` to display the `lblText`.
    label.new(
         time, high, lblText, xloc.bar_time, color = lblColor, style = label.style_label_lower_right,
         textcolor = color.white, size = size.large
     )
```

## ​time()​ and ​time_close()​ functions (cont. 12)

Note that:
- Using [ta.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.change) on a [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) or [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) call’s result is not the only way to detect changes in a higher timeframe. The [timeframe.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.change) function is an equivalent, more convenient option for scripts that do not need to use the UNIX timestamps from HTF bars in other calculations, as it returns a “bool” value directly without extra code.
- The detected monthly opening times do not always correspond to the first calendar day of the month. Instead, they correspond to the first time assigned to a “1M” bar, which can be after the first calendar day. For symbols with overnight sessions, such as “USDJPY” in our example chart, a “1M” bar can also open before the first calendar day.
- Sometimes, the opening time assigned to an HTF bar might not equal the opening time of any chart bar, which is why other conditions such as time == time("1M") cannot detect new monthly bars consistently. For example, on our “USDJPY” chart, the “1M” opening time 2023-12-31T17:00:00-0500 does not match an opening time on the “1D” timeframe. The first available “1D” bar after that point opened at 2024-01-01T17:00:00-0500.

#### Calculating timestamps at bar offsets

The bars_back and timeframe_bars_back parameters of the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions control bar offsets in the calculations, enabling the functions to compute the opening/closing [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) for bars that are before or after the current bar, on a given timeframe, without requiring request.*() calls or history-referencing operations.
