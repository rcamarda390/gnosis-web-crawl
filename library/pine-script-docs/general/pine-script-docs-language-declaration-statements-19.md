---
title: "Declaration statements: ​slippage​ and ​backtest_fill_limits_assumption​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​slippage​ and ​backtest_fill_limits_assumption​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-20.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​slippage​ and ​backtest_fill_limits_assumption​.

## ​slippage​ and ​backtest_fill_limits_assumption​

The slippage parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specifies the default number of ticks that the strategy applies to the fill prices of all [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and [stop orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to simulate [slippage](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). If the argument is a positive “int” value, the strategy adds the specified number of ticks to the fill prices of long orders and subtracts it from the fill prices of short orders. This behavior helps simulate the disparity between expected and actual fill prices that might occur in real-world trading. If the slippage argument is 0 (default), the strategy fills orders at their expected prices without simulating any slippage. Users can change the specified slippage amount via the “Slippage” input in the strategy’s “Settings/Properties” tab.

The backtest_fill_limits_assumption parameter specifies the default number of ticks by which the market price must exceed the prices of [limit orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) before the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) can fill the orders. If the argument is a positive “int” value, the broker emulator fills a limit order at the defined price only if the market price moves past it by the specified number of ticks in the favorable direction. This behavior helps simulate the possibility of [unfilled limit orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), as filling limit orders in the real world requires sufficient liquidity and price action around the limit level. If the argument is 0 (default), the emulator fills orders as soon as the market price reaches the limit price or a more favorable value.

## ​slippage​ and ​backtest_fill_limits_assumption​ (cont. 1)

NoticeLimit verification can cause order fills to occur at different times, depending on how long it takes for the market price to exceed limit levels by the specified amount. This tradeoff is necessary to enable filling limit orders at their verified prices without introducing lookahead bias in the simulation. However, in some cases, it can also cause some limit orders to fill at times that are not possible in the real world. We therefore recommend users understand this price-time tradeoff and analyze their strategies carefully when adding verification to limit orders.
