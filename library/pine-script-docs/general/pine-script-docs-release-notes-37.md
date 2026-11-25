---
title: "Release notes: October 2021"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: October 2021."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-36.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-38.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: October 2021.

## October 2021

Pine Script v5 is here! This is a list of the new features added to the language, and a few of the changes made. See the Pine Script v5 [Migration guide](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) for a complete list of the changes in v5.

#### New features

Libraries are a new type of publication. They allow you to create custom functions for reuse in other scripts. See this manual's page on [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md).

Pine Script now supports [switch](https://www.tradingview.com/pine-script-reference/v5/#kw_switch) structures! They provide a more convenient and readable alternative to long ternary operators and [if](https://www.tradingview.com/pine-script-reference/v5/#kw_if) statements.

[while](https://www.tradingview.com/pine-script-reference/v5/#kw_while) loops are here! They allow you to create a loop that will only stop when its controlling condition is false, or a break command is used in the loop.

New built-in array variables are maintained by the Pine Script runtime to hold the IDs of all the active objects of the same type drawn by your script. They are [label.all](https://www.tradingview.com/pine-script-reference/v5/#var_label.all), [line.all](https://www.tradingview.com/pine-script-reference/v5/#var_line.all), [box.all](https://www.tradingview.com/pine-script-reference/v5/#var_box.all) and [table.all](https://www.tradingview.com/pine-script-reference/v5/#var_table.all).

The [runtime.error()](https://www.tradingview.com/pine-script-reference/v5/#fun_runtime.error) function makes it possible to halt the execution of a script and display a runtime error with a custom message. You can use any condition in your script to trigger the call.

Parameter definitions in user-defined functions can now include a default value: a function defined as f(x = 1) => x will return 1 when called as f(), i.e., without providing an argument for its x parameter.

## October 2021 (cont. 1)

New variables and functions provide better script visibility on strategy information:
- [strategy.closedtrades.entry_price()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.entry_price) and [strategy.opentrades.entry_price()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.entry_price)
- [strategy.closedtrades.entry_bar_index()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.entry_bar_index) and [strategy.opentrades.entry_bar_index()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.entry_bar_index)
- [strategy.closedtrades.entry_time()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.entry_time) and [strategy.opentrades.entry_time()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.entry_time)
- [strategy.closedtrades.size()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.size) and [strategy.opentrades.size()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.size)
- [strategy.closedtrades.profit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.profit) and [strategy.opentrades.profit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.profit)
- [strategy.closedtrades.commission()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.commission) and [strategy.opentrades.commission()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.commission)
- [strategy.closedtrades.max_runup()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.max_runup) and [strategy.opentrades.max_runup()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.max_runup)
