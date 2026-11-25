---
title: "Variable declarations: ​varip​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​varip​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-34.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​varip​ (cont. 1).

## ​varip​ (cont. 1)

The keyword is also compatible with variables that store the IDs of [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), but only if those collections store the following types of data:
- Values of a fundamental type.
- IDs of the [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint), or [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) type.
- IDs for objects of a user-defined type with fields for storing data of only the above types or the IDs of other collections that contain elements of only these types.

A variable declared with [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) typically behaves the same as a variable declared with [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) on historical bars (where the value of the [barstate.ishistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.ishistory) variable is true), because by default, all scripts execute once per bar on that part of the dataset. However, on [realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), which form over time as new ticks become available from the data feed, [indicator](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) and [library](https://www.tradingview.com/pine-script-reference/v6/#fun_library) scripts execute once per tick instead of once per bar. Variables declared with [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) and [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) typically behave differently on these bars.

## ​varip​ (cont. 2)

As noted in the previous section, if a script modifies a [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variable while executing on an open bar, those modifications do not persist. Pine’s rollback process reverts the variable to its last confirmed state as of the previous bar’s close before the script executes on the bar again. This process ensures that the variable stores only confirmed data at the start of each execution, and not any temporary data from ticks that arrive before the bar closes.

By contrast, a variable declared with [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) is not affected by rollback. If a script modifies a variable declared with [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) while executing on an open bar, the variable preserves its new value or reference without reverting to a previous state after the execution ends. The variable’s new data persists across every subsequent execution on that bar and the bars that follow until the script explicitly changes it again.

TipFor advanced details about the rollback process, refer to the [Executions on realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page.

## ​varip​ (cont. 3)

The following indicator script demonstrates how [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables behave differently from [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variables on realtime bars. The script declares two global variables named counter1 and counter2. The first declaration uses the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword, and the second uses [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip). On each execution, the script uses the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator to increment the values of both variables by one, and then plots the resulting values on the chart. The script also colors the background when the value of [barstate.isrealtime](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isrealtime) is true to emphasize realtime bars:
