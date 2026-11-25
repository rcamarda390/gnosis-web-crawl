---
title: "Strategies: How do I place a trailing stop loss? (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How do I place a trailing stop loss? (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-18.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How do I place a trailing stop loss? (cont. 5).

## How do I place a trailing stop loss? (cont. 5)

Note that:
- Because strategies run once per bar, the trailing stop price in this example script updates at the close of each bar. During realtime bars the previous bar’s stop value is used. This approach, while slightly delayed compared to using the built-in trailing stop described in the FAQ entry about how to place a trailing stop loss [using built-in trailing stop functionality](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md), ensures that the trailing stop price is not subject to assumptions about intrabar price movements, and thus avoids repainting.

## How can I set a time-based condition to close out a position?

To close positions after a certain amount of time has passed, track the entry time for each trade and close the position using [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) after the timeout.

Because strategies calculate at the close of each bar on historical data, time-based conditions can only be evaluated at the close, so trade times are assessed in multiples of the chart bar’s duration. Further, if the timeout value is not divisible by the duration of a chart bar, each trade will last at least one additional chart bar. For instance, setting a timeout of 100 seconds on a 1-minute chart effectively means a minimum of two bars before a position can be closed.

In realtime, the same logic applies unless the strategy uses the [calc_on_every_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) parameter, in which case the trade closes as soon as the first tick exceeds the timeout value. Remember that [altering emulator behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) typically introduces [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md).

The following example script calculates the duration of each open trade by comparing the current time against the trade entry time. If a trade’s duration exceeds the specified timeout, the script closes the trade and marks the event with a comment on the chart including the trade’s duration in seconds.

## How can I set a time-based condition to close out a position? (cont. 1)

```
//@version=6
strategy("Close position by timeout", overlay = true)

// @function                Automatically closes all positions that have been open for longer than a specified period.
// @param timeoutInSeconds  (int) The maximum allowed duration for an open trade, measured in seconds.
// @returns                 (void) The function has no explicit return.
closePositionsAfter(int timeoutInSeconds) =>
    if strategy.opentrades > 0
        for i = 0 to strategy.opentrades - 1
            int timeNow = barstate.isrealtime ? timenow : time_close
            int tradeDurationInSeconds = (timeNow - strategy.opentrades.entry_time(i)) / 1000
            if tradeDurationInSeconds >= timeoutInSeconds
                string entryName    = strategy.opentrades.entry_id(i)
                string tradeComment = str.format("Close \"{0}\" by timeout {1}s", entryName, tradeDurationInSeconds)
                strategy.close(entryName, comment = tradeComment, immediately = true)

// Create long and short conditions based on the crossover/under of 2 moving averages.
bool longCondition  = ta.crossover(ta.sma(close,  14), ta.sma(close, 28))
bool shortCondition = ta.crossunder(ta.sma(close, 14), ta.sma(close, 28))

// Place long entry order upon `longCondition`.
if longCondition
    strategy.entry("long", strategy.long)
// Place short entry order upon `shortCondition`.
if shortCondition
    strategy.entry("short", strategy.short)

// Close positions after a configurable number of seconds.
closePositionsAfter(input(1200, "Timeout (seconds)"))
```
