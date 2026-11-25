---
title: "Declaration statements: ​default_qty_type​ and ​default_qty_value​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​default_qty_type​ and ​default_qty_value​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-21.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​default_qty_type​ and ​default_qty_value​.

## ​default_qty_type​ and ​default_qty_value​

The default_qty_type and default_qty_value parameters of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specify the initial default order size for the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) and [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) commands. If a call to either command does not specify an order size, the resulting order uses the default order size defined by these parameters. Users can adjust these properties via the “Default order size” inputs in the script’s “Settings/Properties” tab.

The default_qty_type parameter specifies the default quantity type for each order from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) and [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls. The possible arguments and their effects are as follows:
- [strategy.fixed](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.fixed) – The default order size is a fixed number of contracts, shares, lots, or units, depending on the instrument.
- [strategy.cash](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.cash) – The default size is a fixed number of units of the account currency specified by the [currency](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) argument.
- [strategy.percent_of_equity](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.percent_of_equity) – The default size is a fixed percentage of the strategy’s available equity.

The default argument is [strategy.fixed](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.fixed).

## ​default_qty_type​ and ​default_qty_value​ (cont. 1)

The default_qty_value parameter accepts a “float” value that specifies the amount of the defined quantity type to use as the default order size. The default argument is 1, meaning that the strategy uses the default order size of one contract/share/lot/unit, one unit of the account currency, or one percent of the available equity, depending on the default_qty_type argument.

The specified default order size applies only to the orders from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) and [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls that do not include a qty argument. If a call to either command does include a qty argument, that call creates an order for the number of contracts/shares/lots/units specified by the argument instead of using the default quantity type and value. See the [Position sizing](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page for an example.

NoteThe default_qty_type and default_qty_value parameters do not affect orders from the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) or [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) commands, because those commands create orders specifically for closing trades. The default order size for those commands is the size of the trades to which they apply.
