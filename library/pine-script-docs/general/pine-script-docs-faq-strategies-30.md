---
title: "Strategies: Why does my strategy not place any orders on recent bars?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Why does my strategy not place any orders on recent bars?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-31.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Why does my strategy not place any orders on recent bars?.

## Why does my strategy not place any orders on recent bars?

If a strategy places one or more orders early in the testing range but then stops placing orders, check the following issues:

Total account loss

Check whether the simulated account balance experienced a total loss of equity earlier in the available history. As a result, the account might lack sufficient capital to continue trading the symbol and fail to show trades only in the chart’s recent history.

No exit condition

Some programmers define entry conditions that rely on having no positions currently open. Make sure to explicitly close trades by specifying corresponding exit conditions for all trades. Without explicit instructions to close an open position using [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) or [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) commands, the strategy might display only a single entry order early in the chart’s history and in the strategy report’s [“Trades” tab](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). If trades are not closed, they do not generate results in the report’s [“Metrics” tab](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

## Why is my strategy repainting?

Pine scripts repaint if they behave differently on historical and realtime bars. If strategies repaint, their backtesting results are not reliable because they do not accurately represent the strategy’s behavior in realtime.

Some strategy properties cause repainting:
- The [calc_on_every_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) setting causes a strategy to recalculate with every price update, which may cause orders and alerts to trigger during the formation of a bar in realtime. By contrast, on historical bars, calculations are performed at the close of the bar.
- The [calc_on_order_fills](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) setting causes a strategy to recalculate immediately after simulating an order fill. For example, this feature is particularly useful for strategies that rely on entry prices to set exit prices on the entry bar, rather than waiting for the bar to close, such as the first example script in the FAQ entry [How can I set stop-loss and take-profit levels as a percentage from my entry point using calc_on_order_fills?](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) However, using this setting can introduce lookahead bias into the strategy, leading to potentially unrealistic outcomes. For instance, if a strategy’s entry conditions are met within a bar that also triggers an exit, the strategy would execute an entry order within the same bar on the next tick. On historical bars, such entries could occur at any of the bar’s [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), or [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) (OHLC) prices, resulting in entry prices that are unrealistically favorable.
