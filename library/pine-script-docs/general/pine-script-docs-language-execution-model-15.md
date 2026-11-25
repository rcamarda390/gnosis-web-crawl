---
title: "Execution model: Executions on realtime bars (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on realtime bars (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-16.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on realtime bars (cont. 2).

## Executions on realtime bars (cont. 2)

Likewise, the system does not preserve the temporary states of built-in variables that hold values for the current bar. Before the new script execution, it sets the variables to use the bar’s most recent data. For instance, the system updates [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) with the latest, highest, and lowest prices reported since the bar’s opening time.

Reset changes to var variables

Variables that use the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword in their declaration remain initialized after the first time that their scopes execute on a bar’s closing tick. Their assigned values or references persist across subsequent bars, changing only after [reassignment](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) or compound assignment operations.

Although these variables preserve data across successive bars, they do not preserve data across executions on the ticks of an open bar. Rollback reverts all variables declared with [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) before the current bar to the last committed states in the time series as of the previous bar.

For instance, if a variable declared with [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) has a value of 20 on the open bar and 19 on the previous bar, the variable’s value reverts to 19 before the script executes on the next tick of the same bar. The temporary value of 20 does not persist.

Replace plotted outputs

## Executions on realtime bars (cont. 3)

The plot*(), [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor), [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor), and [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) functions create visual outputs on every bar. These outputs are temporary on the open realtime bar. When the script executes again after rollback, the new outputs for the bar from calls to these functions replace the ones from the previous tick.

For example, when the expression plot(close) executes on the open bar, it displays the bar’s latest [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value as of the current execution. However, the plotted result is temporary until the bar closes. After rollback, the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable updates, then the script calls [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) again on the next execution to replace the output from the previous tick and display the new value.

Remove and revert objects

[User-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and special types, such as [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), are [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). They define structures from which scripts create objects – independent entities that store data elsewhere in memory. Variables of these types hold references (IDs) that provide access to specific objects and their data; the variables do not store objects directly.
