---
title: "Strategies: How do I move my stop-loss order to breakeven? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How do I move my stop-loss order to breakeven? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-14.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How do I move my stop-loss order to breakeven? (cont. 1).

## How do I move my stop-loss order to breakeven? (cont. 1)

```
//@version=6
strategy("Move stop to breakeven", overlay = true)

float stopSizeInput   = input.float(5.0, "SL %", minval = 0.0) / 100.0
float profitSizeInput = input.float(5.0, "TP %", minval = 0.0) / 100.0
float breakEvenInput  = input.float(50,  "BE %", minval = 0.0, maxval = 100) / 100.0

//@variable Is `true` on every 100th bar.
bool buyCondition = bar_index % 100 == 0

//@variable Stop-loss price for exit commands.
var float stopLoss   = na
//@variable Take-profit price for exit commands.
var float takeProfit = na
//@variable Price that, if breached, sets the stop to breakeven.
var float breakEvenThreshold = na

// Place orders when `buyCondition` is true and we are not in a position.
if buyCondition and strategy.position_size == 0.0
    stopLoss           := close * (1.0 - stopSizeInput)
    takeProfit         := close * (1.0 + profitSizeInput)  // Set the breakeven threshold.
    breakEvenThreshold := close * (1.0 + profitSizeInput * breakEvenInput)
    strategy.entry("buy", strategy.long)

// If the breakeven threshold is exceeded while in a position, set the stop to the entry price.
if high >= breakEvenThreshold and strategy.position_size != 0
    stopLoss := strategy.position_avg_price

//@variable Is `true` on the bar on which a trade exits.
bool isExitBar = strategy.closedtrades.exit_bar_index(strategy.closedtrades - 1) == bar_index
//@variable Condition to determine when plots are displayed.
bool showPlots = strategy.position_size != 0 or buyCondition or isExitBar
// Plot the entry price, stop loss, take-profit, and the breakeven threshold.
plot(strategy.position_avg_price,         "BE", chart.fg_color, style = plot.style_linebr)
plot(showPlots ? stopLoss           : na, "SL", color.red,                 style = plot.style_linebr)
plot(showPlots ? takeProfit         : na, "TP", color.green,               style = plot.style_linebr)
plot(showPlots ? breakEvenThreshold : na, "TG", color.blue,                style = plot.style_circles)

// Place a bracket order using the `stopLoss` and `takeProfit` values.
// We call it on every bar so that the stop level is updated when the breakeven threshold is exceeded.
strategy.exit("exit", "buy", stop = stopLoss, limit = takeProfit)
```

## How do I move my stop-loss order to breakeven? (cont. 2)

Note that:
- This strategy uses [strategy.position_avg_price](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_avg_price) as the breakeven level. However, the real breakeven price of a trade is affected by slippage and commission.
