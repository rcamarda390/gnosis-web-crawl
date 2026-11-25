---
title: "Strategies: Margin and leverage"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Margin and leverage."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-58.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-60.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Margin and leverage.

## Margin and leverage

Margin is the minimum percentage of a market position that a trader must hold in their account as collateral to open and maintain that position. With a margin of 100%, the trader must cover the entire position using their account’s available funds. With a margin of 25%, the trader must cover only one-fourth of each position using their account’s funds to maintain a loan for the other three-fourths from the broker. Most brokers define a trader’s margin requirements based on a specified leverage amount, where leverage is the inverse of margin. For example, a leverage ratio of 4:1 is equivalent to 25% margin. A trader can open a position for up to four times their available funds when using this amount of leverage, because they must maintain only a fourth of each position’s size as collateral. In other words, the trader has four times the purchasing power that they would otherwise have when trading using only their account’s funds.

The margin_long and margin_short parameters of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement define the default required margin percentages for long and short trades, respectively. The strategy converts the specified percentages to leverage ratios and uses those ratios as the default values for the “Long leverage” and “Short leverage” inputs in the “Settings/Properties” tab. The default argument for both parameters is 100, which is equivalent to a leverage ratio of 1:1.

## Margin and leverage (cont. 1)

NoticeA margin requirement of less than 0.2% (i.e., leverage greater than 500:1) is typically unrealistic in a real-world market. Using unrealistic levels of margin in a strategy can cause very misleading backtest results. Furthermore, using a margin of 0% is extremely misleading because it is equivalent to infinite leverage, which is impossible to achieve in any live trading environment. Therefore, when setting a strategy’s margin via the margin_* parameters, or adjusting leverage using the “Leverage *” inputs, we recommend specifying realistic values that align with current market conditions.

Trading with less than 100% margin can significantly increase a trader’s potential profits and their potential losses. In real-world trading, if the loss from a position causes the trader’s available margin to fall below the required margin, the broker issues a margin call, which is a demand for the trader to immediately deposit additional funds to cover the loss. If the trader fails to meet the demand, or if the losses reach beyond the broker’s limits, the broker forcibly liquidates all or part of the position to prevent further losses that the trader cannot cover.
