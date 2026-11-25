---
title: "Execution model: Executions on realtime bars (cont. 10)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on realtime bars (cont. 10)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-20.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on realtime bars (cont. 10).

## Executions on realtime bars (cont. 10)

Additionally, if the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement includes calc_on_order_fills = true or the user selects the “On order fill” checkbox in the strategy’s execution settings, the script executes on each tick where the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills an order. With this behavior, the system can execute the script multiple times on the open bar, but only on the ticks where an order fill occurs.

NoteRollback typically occurs only after script executions on realtime bars. However, it can also happen on historical bars for strategies that use the “On order fill” or “On history bar tick* execution settings, because such scripts can execute more than once on each historical bar.

To summarize the general process for script executions on realtime bars:
- An [indicator](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [library](https://www.tradingview.com/pine-script-reference/v6/#fun_library) script executes on the first available tick in an open realtime bar, then once per update to recalculate the results for the bar using the latest data. A [strategy](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) script executes only on the bar’s closing tick by default, but users can modify its calculation behavior to allow executions while the bar is open.
- Before each new script execution on an open bar, the runtime system executes a rollback process, which reverts all applicable variables, expressions, and objects to their last committed states as of the previous bar’s close.
- After the script executes on an elapsed realtime bar’s closing tick, the system commits necessary data from that execution to the [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) for access on later bars. It does not commit the data from executions on the bar’s unconfirmed values from previous ticks.

## Events that trigger script executions

Several events cause a script to load and execute across all the available bars in a dataset. The specific events that trigger the loading process depend on where the script runs.

For a script on the [chart](https://www.tradingview.com/chart/), the following events always cause the script to load and perform new executions on every bar:
- The user adds the script to the chart for the first time from the Pine Editor or the “Indicators, metrics, and strategies” menu.
- The user saves an update to the script while it is active on the chart.
- The chart is refreshed while the script is active.

Other events also trigger the loading process for a script on the chart. However, these events do not always cause new script executions on past bars. The results from running a script with a unique combination of settings are often temporarily cached. If cached data exists for a selected combination of settings, the system loads the script using that data. See the [Caching](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section for more information.
