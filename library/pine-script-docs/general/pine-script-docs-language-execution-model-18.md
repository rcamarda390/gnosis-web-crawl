---
title: "Execution model: Executions on realtime bars (cont. 8)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on realtime bars (cont. 8)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-19.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on realtime bars (cont. 8).

## Executions on realtime bars (cont. 8)

When rollback occurs, the runtime system reverts the internal data of the [ta.rsi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.rsi) call to its last committed state, erases the state of the rsi variable, and deletes the latest [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) object. However, the system does not revert the executions variable because it uses the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword.

After rollback, the system updates the built-in [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), and barstate.* variables using the current bar’s latest data, and the new execution begins. The script evaluates the [ta.rsi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.rsi) call using the new [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price and reinitializes the rsi variable with the returned value. Then, it increases the executions value by one, evaluates [ta.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.change) again, and creates a new label at the bar’s current high price to show the updated result. Lastly, it evaluates the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) calls to replace the bar’s plotted visuals. The last bar’s label remains purple because the bar is still open, but the background color is now orange because [barstate.isrealtime](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isrealtime) is true:

As subsequent updates become available from the data feed, the pattern of rollback and re-execution continues, and the script’s outputs for the bar update with each new execution:

## Executions on realtime bars (cont. 9)

The last time that rollback and another execution occur on this bar is after the closing tick, when the bar becomes an elapsed realtime bar. After the final execution, the bar’s label is gray because [barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isconfirmed) is true. The runtime system then commits necessary data from this execution to the [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) for calculations on future bars.

Then, a new realtime bar opens after another update from the data feed, and the execution pattern continues:

Note that:
- Although the previous bar is now confirmed, it still has an orange background corresponding to a realtime state because it closed after the script’s loading time. When the script later reloads after an [execution-triggering event](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), that bar becomes historical.

It’s important to note that [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) often execute differently than indicators on realtime bars. By default, they execute only once per bar at each closing tick without undergoing rollback. However, users can modify a strategy’s [calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to allow rollback and re-execution on a bar before its closing tick.

If the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement includes calc_on_every_tick = true, or if the user selects the “On realtime bar tick” checkbox in the strategy’s [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings, the script executes on a realtime bar after each new update from the data feed, similar to an indicator.
