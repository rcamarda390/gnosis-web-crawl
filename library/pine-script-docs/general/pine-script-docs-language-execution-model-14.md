---
title: "Execution model: Executions on realtime bars"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on realtime bars."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-15.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on realtime bars.

## Executions on realtime bars

After a script running on the chart or in an alert executes across all historical bars in a dataset, the runtime system continues to execute the script on the current bar, if it is open, and on any new bars that form later. We refer to these bars as realtime bars, because they represent incoming data from a separate data feed that the script can access only after it finishes loading.

As explained in the previous section, historical bars represent confirmed data points. By contrast, a realtime bar represents an initially unconfirmed data point that evolves as new updates (ticks) arrive from the realtime data feed. With each new tick, the bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume), and other values update to represent the latest data while the bar remains open. After the bar closes, it becomes an elapsed realtime bar, whose values no longer change. Then, a new realtime bar opens after another tick arrives, and that bar updates as new data becomes available.

TipScripts can identify which bars have a realtime state with the [barstate.isrealtime](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isrealtime) variable. Its value is true for every bar that closes after the script’s loading time and false for all previous bars. Additionally, scripts can detect closed bars with the [barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isconfirmed) variable. To learn more about these and other barstate.* variables, refer to the [Bar states](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md) page.

## Executions on realtime bars (cont. 1)

As an [indicator](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [library](https://www.tradingview.com/pine-script-reference/v6/#fun_library) script runs on an open realtime bar, its compiled code executes once after every new update from the data feed. With each new execution, the script recalculates its results for that bar using the latest data. Consequently, the states of the script’s variables, expressions, and objects can change with each new execution while the bar remains open. The system commits the script’s data for the realtime bar only after the bar closes.

After each script execution that occurs before a bar’s closing tick, the runtime engine executes a rollback process. Rollback resets applicable script data to the latest committed states in the [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). This process enables the script to recalculate the bar’s results using only the latest available data – without the influence of temporary data from executions on the bar’s previous ticks.

Below, we explain how recalculation and rollback affect a script’s data and outputs, along with some notable exceptions to this process:

Reinitialize variables

The runtime system erases the states of any variables that the script initializes during its executions before a bar’s close, excluding those declared using the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword. When the script executes again after rollback, it reinitializes the variables with new values or references based on the latest available data.
