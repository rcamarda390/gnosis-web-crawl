---
title: "Strategies: How can I calculate custom statistics in a strategy? (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How can I calculate custom statistics in a strategy? (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-29.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How can I calculate custom statistics in a strategy? (cont. 2).

## How can I calculate custom statistics in a strategy? (cont. 2)

Note that:
- The strategy incorporates [trading costs](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). Failing to account for these costs can lead to an unrealistic perception of strategy performance and diminish the credibility of test results.
- We round the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) (OHLC) built-in variables to the symbol’s precision. This rounding ensures that any statistics the script calculates align within the strategy report and with strategy order-related built-in variables.
- The script creates global variables changeInOpenTrades and changeInClosedTrades for the changes in built-in variables for open and closed trades so that it calls the [ta.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.change) function on every bar for consistency. See the [Storing and using data from previous bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page to learn more.

## How do I incorporate leverage into my strategy?

Trading with leverage means borrowing capital from a broker to control larger position sizes than the amount of capital risked. This amplifies both potential profits and losses, making it a powerful but risky tool. The amount of the trader’s capital that they risk is called the margin.

For example, setting a 20% margin ratio means that the trader’s balance funds only 20% of the position’s value, allowing positions up to five times the account balance. A margin ratio of 20% is therefore the same as 5:1 leverage. With an available balance of $10,000 and a 20% margin setting, a strategy can open positions up to $50,000 in value.

Pine Script strategies can simulate trading with leverage by specifying margin requirements for long and short positions. Users can adjust the “Margin for long positions” and Margin for short positions” in the strategy’s “Properties” tab. Programmers can set the default margin in the script using the margin_long and margin_short parameters in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration function.

NoticeIf a leveraged trade, or even a short trade with 1:1 leverage, incurs significant losses that cause the strategy’s account balance to drop below the required margin, the broker emulator initiates a margin call event by liquidating four times the amount required to cover the loss. This behavior helps prevent constant margin calls on subsequent bars.

For more information on using leverage in strategies, see the Help Center article [How do I simulate trading with leverage?](https://www.tradingview.com/support/solutions/43000717375-how-do-i-simulate-trading-with-leverage/)

## Can you hedge in a Pine Script strategy?

When traders offset the risk of one position by opening another position at the same time, this is called hedging.

The main ways to hedge an open position are:
- By opening a second position in a related asset that is expected to move in the opposite direction to the first asset.
- By opening a short position to offset a long position or vice-versa.
- By using derivatives such as options.

Strategies cannot use these methods, because Pine strategies can only have positions open in one direction at a time, either long or short. Pine strategies run on only the chart asset and cannot open positions in different assets.
