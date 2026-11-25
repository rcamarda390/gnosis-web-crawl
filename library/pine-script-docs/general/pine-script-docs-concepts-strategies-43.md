---
title: "Strategies: Currency (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Currency (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-42.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-44.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Currency (cont. 3).

## Currency (cont. 3)

```
//@version=6
strategy("Currency Test", currency = currency.EUR)

if last_bar_index - bar_index < 500
    // Place an entry order with a size that results in a P/L of `syminfo.pointvalue` units of chart currency per tick.
    strategy.entry("LE", strategy.long, math.round_to_mintick(1.0 / syminfo.mintick))
    // Place exit orders one tick above and below the "LE" entry price,
    // meaning each trade closes with one point of profit or loss in the chart's currency.
    strategy.exit("LX", "LE", profit = 1, loss = 1)

// Plot the absolute change in `strategy.netprofit / syminfo.pointvalue`, which represents 1 chart unit of profit/loss.
plot(
     math.abs(ta.change(strategy.netprofit / syminfo.pointvalue)), "1 chart unit of profit/loss in EUR",
     color = color.fuchsia, linewidth = 4
 )
// Plot the requested currency rate.
plot(request.currency_rate(syminfo.currency, strategy.account_currency), "Requested conversion rate", color.lime)
```

Note that:
- If a strategy executes on a chart with a timeframe higher than “1D”, it uses the data from one day before each historical bar’s closing time in currency conversions. For example, on a weekly chart, the strategy performs currency conversions using the confirmed rate from the previous Thursday’s close. However, it still uses the latest confirmed daily rate on realtime bars.

## Altering calculation behavior

Similar to an indicator, a strategy script executes across all historical chart bars in order, then continues to execute across realtime bars that become available after updates from the data feed. However, while indicators always executes once per bar on historical bars and once per tick on realtime bars, a strategy script can execute differently on historical bars, realtime bars, or both, depending on the selected strategy properties.

TipUnderstanding how these settings impact a strategy requires some knowledge of Pine’s [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). Therefore, we recommend reviewing [the basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) of the model before exploring the information below.

Unless otherwise specified, a strategy script executes strictly once per closed bar, regardless of whether a bar is part of the historical dataset or a new bar from the realtime data feed. If the current bar is open, the strategy waits until the bar closes before updating calculations or placing new orders. Additionally, each new order in the strategy’s simulation has a one-tick delay by default. Therefore, when using these default behaviors, a strategy places orders on a bar only when it reaches the bar’s close, and the earliest point at which the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) can fill those orders is at the open of the following bar.
