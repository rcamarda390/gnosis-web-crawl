---
title: "Declaration statements: ​commission_type​ and ​commission_value​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​commission_type​ and ​commission_value​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-24.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​commission_type​ and ​commission_value​.

## ​commission_type​ and ​commission_value​

The commission_type and commission_value parameters of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specify the default commission fees that the broker emulator applies to the strategy’s simulated transactions. Users can customize the strategy’s commission settings via the “Commission” inputs in the “Settings/Properties” tab.

The commission_type parameter determines the default commission type for each executed order. The possible arguments and their effects are as follows:
- [strategy.commission.cash_per_order](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.commission.cash_per_order) – The default commission for each transaction is a fixed number of units in the strategy’s [account currency](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md).
- [strategy.commission.cash_per_contract](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.commission.cash_per_contract) – The commission is a fixed account currency amount for each traded contract/lot/share/unit.
- [strategy.commission.percent](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.commission.percent) – The commission is a fixed percentage of each transaction’s value.

The default argument is [strategy.commission.percent](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.commission.percent).

## ​commission_type​ and ​commission_value​ (cont. 1)

The commission_value parameter accepts a positive “int” or “float” value specifying the default fee amount for the commission type. For example, if the value is 1, the strategy simulates a fee of one unit of the account currency per transaction, one unit of the account currency per contract/share/lot/unit, or one percent of each transaction’s size by default, depending on the commission_type value. The default argument is 0, meaning that the strategy does not simulate commission unless the user specifies a nonzero value for the first “Commission” input in the “Properties” tab.

See the [Commission](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page for an example of how changing the commission_* arguments can affect a strategy’s simulated performance results.

## ​close_entries_rule​

The close_entries_rule parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement determines the order in which the strategy simulation closes the trades in an open market position. It accepts one of two “string” arguments: "FIFO" or "ANY". If the value is "FIFO", the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) follows First In, First Out (FIFO) rules when closing market positions. Under these rules, the earliest open trade is always the first to close, regardless of the entry IDs specified by the script’s [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) or [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close) calls. If the value is "ANY", the broker emulator ignores FIFO rules and closes the trades specified by the exit commands, even if an earlier trade with a different entry ID is open. The default is "FIFO".

NoteUsers cannot customize a strategy’s exit order rules from the script’s “Settings/Properties” tab, unlike other strategy properties. The only way to change this property is by specifying a close_entries_rule argument in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement.

Refer to the [Closing a market position](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page for an example of how changing the close_entries_rule argument can affect a strategy’s exit behavior.
