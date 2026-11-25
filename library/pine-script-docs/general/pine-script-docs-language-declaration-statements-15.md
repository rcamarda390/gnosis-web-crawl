---
title: "Declaration statements: ​strategy()​ (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​strategy()​ (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-16.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​strategy()​ (cont. 3).

## ​strategy()​ (cont. 3)

TipProgrammers can convert compatible indicator scripts into strategies by replacing the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement with the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, using the same arguments, then adding calls to commands such as [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) and [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) to create orders. See an example in the [How can I turn my indicator into a strategy](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md) section of the [Strategies FAQ page](by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md).

The unique parameters in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement define the default properties of the strategy simulation, including the initial simulated capital, default order sizes, hypothetical trading costs, and calculation behaviors. The sections below explain these unique parameters. To learn about the other parameters that are common to both indicators and strategies, see the [indicator()](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) section above.

For detailed information about how to use the unique [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function parameters and the built-ins in the strategy namespace, refer to the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page.

## ​pyramiding​

The pyramiding parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement accepts an “int” value specifying the default maximum number of open trades, from the orders created by [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls, that a strategy allows for a single position. The default argument is 1, meaning that the strategy can open only one long or short trade at a time using orders from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls and cannot execute another entry order in the same direction until after the existing trade closes. Users can adjust the script’s pyramiding limit without editing the code by using the “Pyramiding” input in the script’s “Settings/Properties” tab.

Note[Pyramiding](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) affects only entry orders from calls to the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command; it does not affect the behavior of orders from [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls.

The following example strategy uses two calls to the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to create [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) for entering long and short trades. The call for long orders executes once every five bars, excluding multiples of 30, and the one for short orders executes once every 30 bars. The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement includes the argument pyramiding = 3, meaning that the strategy can enter up to three trades for the same position using [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls by default.
