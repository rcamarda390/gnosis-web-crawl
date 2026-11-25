---
title: "Strategies: Lookahead bias"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Lookahead bias."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-70.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-72.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Lookahead bias.

## Lookahead bias

One typical issue in backtesting strategies that request alternate timeframe data, use repainting variables such as [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow), or [alter calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) for intrabar order fills, is the leakage of future data into the past during evaluation. We refer to this behavior as lookahead bias. Not only is lookahead bias a common cause of unrealistic strategy results, because the future is always unknown, but it is also one of the common causes of strategy [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md).

Traders can often confirm whether a strategy has lookahead bias by forward testing it on realtime data, where no known data exists beyond the latest bar. Because there is no future data to leak into the past on realtime bars, the strategy will behave differently on historical and realtime bars if it is affected by lookahead bias.

## Lookahead bias (cont. 1)

To eliminate lookahead bias in a strategy:
- Do not use repainting variables that leak future values into the past in the strategy’s order placement or cancellation logic.
- Do not include [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on) in request.*() calls without offsetting the data series with the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md), especially when requesting data from a higher timeframe. See the [lookahead](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page for more information.
- When using the “On order fill” [Script execution](https://www.tradingview.com/support/solutions/43000786178/) setting, avoid using the current values of built-in variables that hold price or volume data for each bar. During the script’s historical executions, the current value of a variable such as [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) always refers to the final value as of the bar’s closing tick, even while the script executes on the bar’s first tick. See the [calc_on_order_fills](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section above to learn more about this behavior.

## Selection bias

Selection bias occurs when a trader analyzes performance results for a set of specific instruments, timeframes, or testing ranges while ignoring others. This bias can distort the trader’s perspective of the strategy’s robustness, thus impacting trading decisions and performance optimizations. Traders can reduce the effects of selection bias by evaluating their strategies on multiple, ideally diverse datasets, and avoiding ignoring poor performance results or “cherry-picking” testing ranges.

## Overfitting

A common problem when optimizing a strategy based on backtest results is overfitting (“curve fitting”), which refers to tailoring the strategy for improved performance on specific datasets. A strategy that suffers from overfitting often fails to perform well on new, unseen data. One widely-used approach to help reduce overfitting and promote better generalization is to split an instrument’s data into two or more parts to test the strategy outside the sample used for optimization. This process is often known as “in-sample” (IS) and “out-of-sample” (OOS) backtesting.

When using this approach, traders optimize strategy parameters on the IS data. Then, they test the optimized configuration on the OOS data without additional fine-tuning. Although this technique and other, more robust approaches might provide a glimpse into how a strategy might fare after optimization, traders should still exercise caution. No trading strategy can guarantee future performance, regardless of the data used for optimization and testing, because the future is inherently unknown.
