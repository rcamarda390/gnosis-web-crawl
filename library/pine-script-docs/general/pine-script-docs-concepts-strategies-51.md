---
title: "Strategies: ​calc_on_every_history_tick​ (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​calc_on_every_history_tick​ (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-50.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-52.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​calc_on_every_history_tick​ (cont. 4).

## ​calc_on_every_history_tick​ (cont. 4)

```
//@version=6
strategy(
    "Executions on all historical ticks demo", overlay = true, behind_chart = false,
    default_qty_type = strategy.percent_of_equity, default_qty_value = 2,
    calc_on_every_history_tick = true
)

//@variable A persistent variable that tracks the current bar's opening time.
varip int openTime = 0
//@variable A persistent variable that tracks the `close` value on each bar's *first* tick (i.e., the opening price).
varip float firstPrice = na

// The local scope of this structure executes only on the first tick of each bar, because the `time` variable's
// value changes only once per bar.
if time != openTime
    // Update the `openTime` variable, preventing subsequent executions of the scope on the same bar.
    openTime   := time
    // Update the `firstPrice` variable to store the current `close` value.
    // When using the "On history bar tick" setting, the value is the price as of the historical bar's *first tick*.
    // When not using the setting, the value consistently equals the historical bar's *final* closing price.
    firstPrice := close

// Calculate the highest high and lowest low over the latest 10 bars.
float highest = ta.highest(high, 10)
float lowest  = ta.lowest(low, 10)

// When using the "On history bar tick" setting, this variable's value is `true` for each tick historical tick
// where the *current* price is less than the price on the bar's first tick and not equal to the current highest high
// or lowest low.
// Without this setting enabled, the condition is *never* `true` on historical bars, because `close` and `firstPrice`
// both refer to the *same value*.
bool entryCondition = close < firstPrice and close != highest and close != lowest

if entryCondition
    // Place a long entry order on the current tick.
    strategy.entry("Entry", strategy.long)
    // Place take-profit and stop-loss orders at the current tick's `highest` and `lowest` values, respectively.
    strategy.exit("Exit", "Entry", limit = highest, stop = lowest)

// Plot the `highest` and `lowest` series for visual reference.
plot(highest, "10-bar high", color.green)
plot(lowest, "10-bar low", color.red)
```

## ​calc_on_every_history_tick​ (cont. 5)

Note that:
- This script simulates historical trades only while using the “On history bar tick” setting. Without the setting enabled, the value of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable on historical bars always represents the final closing price rather than the intrabar price on each tick. Therefore, when the script reassigns the firstPrice variable on any historical bar, that variable also stores the bar’s final price, and the close < firstPrice condition consistently evaluates to false, resulting in no trades.
- By default, this script does not simulate trades on realtime bars, because it executes only once at each bar’s close on that part of the dataset. To enable trades on realtime bars, select the “On realtime bar tick” checkbox in the “Script execution” settings or add calc_on_every_tick = true to the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.
- By default, the broker emulator fills the strategy’s orders based on the chart prices of each historical bar, because the script uses the default level of [historical bar detail](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). Users can simulate the trades using more granular prices by selecting the “High” option in the script’s [Bar detalization](https://www.tradingview.com/support/solutions/43000786180/) settings or including use_bar_magnifier = true in the declaration statement.
