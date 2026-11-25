---
title: "Execution model: Executions on realtime bars (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on realtime bars (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-17.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on realtime bars (cont. 4).

## Executions on realtime bars (cont. 4)

If a script creates objects on an open bar and does not assign their references to variables declared with the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword, the rollback process removes those objects. During the next execution on the open bar, the script creates new objects if the updated logic allows it.

For example, if a script calls [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) to create a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) object on the open bar, the system deletes that object during rollback. On the next execution, the script evaluates [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) again, creating a new label that replaces the output. The label created on the previous tick no longer exists.

Similarly, for objects of built-in or user-defined types with references assigned to [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variables, the rollback process reverts any changes to those objects that occur on the open bar. The only exception is for [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) with fields that include the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword. See the [Objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) page for more information.

Exceptions

## Executions on realtime bars (cont. 5)

The runtime system does not revert all the data from script executions on an open bar. The following are notable exceptions to the rollback process:
- Variables or fields declared with the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword do not revert to a previously committed state. They persist across all script executions after initialization, even those on the ticks of an open realtime bar.
- Logged messages in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane do not disappear after rollback. The messages from any log.*() calls during executions on the ticks of realtime bars remain in the pane until the script reloads.
- The data from [strategy orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) placed or filled on the ticks within a bar is not subject to rollback. If a strategy script creates orders or the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills orders on an open bar, the data from those events persists.
- Rollback does not erase logs for [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) from the “Alerts” menu. All messages from a script alert remain visible until the user restarts the alert.
- Runtime errors from the system or the [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) function completely stop script executions. If an error occurs at any point while a script executes on an open bar, the system halts the script and does not revert the error after new updates from the data feed.
