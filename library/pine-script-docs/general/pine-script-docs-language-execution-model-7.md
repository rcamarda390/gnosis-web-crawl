---
title: "Execution model: Realtime bars (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Realtime bars (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-8.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Realtime bars (cont. 4).

## Realtime bars (cont. 4)

Note that:
- Only the values for a realtime bar’s final tick become part of the internal time series. The values from ticks before the bar’s close are not saved.
- The [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) function returns a value of the “input int” qualified type. Values qualified as “input” are established before the first script execution, and they remain consistent throughout the script’s runtime. If the user changes the “Length” input to a new value, the script restarts to perform new calculations across the dataset using that value. See the [Inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) page and the [Qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn more about script inputs and the “input” qualifier.
- If the script restarts, all the realtime bars from the previous script run become historical bars in the new run. Therefore, after restarting, the script executes only once on each of those bars and does not highlight their background.

NoteStrategy scripts do not execute in the same way as indicators by default; they execute only once on every bar, including all realtime bars. Calculations occur on each realtime bar only after the bar closes. Users can change this behavior with the calc_on_every_tick, calc_on_order_fills, and calc_on_every_history_tick parameters of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function. See the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more about strategy scripts and how they differ from indicators.

## The details

The following sections provide in-depth details about Pine’s execution model, including the mechanics of executions on [historical bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and [realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), which [events](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) trigger script executions, and how the runtime system maintains data across executions in a [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) format.

TipNew to Pine Script? To make the most of the advanced information below, start by learning [The basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and understanding other core concepts – such as the [type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md), [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), and [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) – before venturing further.

## Executions on historical bars

When a script loads on the chart or in another location after an [execution-triggering event](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), its compiled source code executes on every accessible bar in the current dataset in order, starting with the first bar.

NoteThe first bar that a script accesses depends on the calc_bars_count parameter of its [declaration statement](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) and the limits of the user’s plan. If the calc_bars_count argument is a nonzero value that is less than or equal to the plan’s [bar limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md), script executions begin at the specified number of bars before the latest bar. Otherwise, executions start at the earliest available bar.
