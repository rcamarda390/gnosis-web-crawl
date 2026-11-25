---
title: "Strategies: How can I configure a bracket order with a specific risk-to-reward (R:R) ratio? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How can I configure a bracket order with a specific risk-to-reward (R:R) ratio? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-20.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How can I configure a bracket order with a specific risk-to-reward (R:R) ratio? (cont. 1).

## How can I configure a bracket order with a specific risk-to-reward (R:R) ratio? (cont. 1)

```
//@version=6
strategy("R:R demo", overlay = true)

// Declare the stop size in ticks and the risk-to-reward ratio as inputs.
int   lossSizeInput   = input.int(300,   "Loss size (in ticks)", minval = 0)
float riskRewardInput = input.float(2.0, "Risk/Reward multiple", minval = 0)

// Create long and short entry conditions on MA crossover/crossunder, as long as we are not in a position.
float ma1 = ta.sma(close, 14), float ma2 = ta.sma(close, 28)
bool buyCondition  = ta.crossover(ma1,  ma2) and strategy.position_size == 0
bool sellCondition = ta.crossunder(ma1, ma2) and strategy.position_size == 0

// Place orders when `buyCondition` or `sellCondition` is true.
if buyCondition
    strategy.entry("buy", strategy.long)
if sellCondition
    strategy.entry("sell", strategy.short)

// Define exit point for the entries based on a predefined loss size.
// Calculate the profit target by multiplying the loss size with the user-defined risk-to-reward ratio.
strategy.exit("exit", loss = lossSizeInput, profit = lossSizeInput * riskRewardInput)

// Calculate the price equivalent of the profit and loss level.
float tradeBias       = math.sign(strategy.position_size)
float stopLossPrice   = strategy.position_avg_price - (tradeBias * lossSizeInput * syminfo.mintick)
float takeProfitPrice = strategy.position_avg_price + (tradeBias * lossSizeInput * syminfo.mintick * riskRewardInput)

// Plot the entry price, the stop price, and the price of the take-profit order.
plotEntry = plot(strategy.position_avg_price, "Entry price", color.new(color.gray, 70), style = plot.style_linebr)
plotStop  = plot(stopLossPrice,               "Stop-loss price",   color.red,   style = plot.style_linebr)
plotTP    = plot(takeProfitPrice,             "Take-profit price", color.green, style = plot.style_linebr)

// Highlight the R:R ratio by shading the area between the entry and the stop and the entry and the take-profit.
fill(plotStop, plotEntry, color.new(color.red,   80))
fill(plotTP, plotEntry, color.new(color.green, 80))
```

## How can I risk a fixed percentage of my equity per trade?

Adjusting the position size to risk a fixed percentage of equity normalizes risk exposure, regardless of equity fluctuations, and helps avoid disproportionate risks across a strategy’s trading history.

Calculate the position size so that as the stop distance increases, the position size decreases, and vice-versa, to maintain a constant risk percentage:
1.

Calculate monetary risk per contract by multiplying the stop distance in ticks by the monetary value of each tick ([syminfo.mintick](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.mintick)) and by the number of units each contract represents ([syminfo.pointvalue](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.pointvalue)).
1.

Determine risk amount by multiplying the current equity ([strategy.equity](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.equity)) by the percentage of equity that you want to risk.
1.

Calculate position size by dividing the risk amount by the risk per contract.

TipSmaller stop distances require larger position sizes to achieve a specific fixed risk. In some cases, the strategy might require increased leverage to achieve the required sizes. To prevent the strategy from entering trades with increased leverage, set the strategy’s margin requirements to 100% by passing a value of 100 (default) to the margin_long and margin_short parameters of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. Alternatively, set the “Margin for long/short positions” inputs to 100 in the script’s “Settings/Properties” tab. To learn more about leverage and margin in strategies, see [this Help Center article](https://www.tradingview.com/support/solutions/43000717375-how-do-i-simulate-trading-with-leverage/).
