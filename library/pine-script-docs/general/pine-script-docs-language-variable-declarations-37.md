---
title: "Variable declarations: ​varip​ (cont. 10)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​varip​ (cont. 10)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-36.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​varip​ (cont. 10).

## ​varip​ (cont. 10)

If we select the “On realtime bar tick” checkbox in the strategy’s [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings, the script executes on each new tick in a realtime bar, similar to an indicator. With this change, the plot for the counter2 variable diverges from that of the counter1 variable on realtime bars:

If we select the “On order fill” checkbox, the script executes again on any bar where the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills an order. By default, the emulator assumes that the open, high, low, and close of historical bars are all valid ticks for filling orders, and our script creates a new order on every available tick. With this change, in addition to incrementing by the number of ticks on each realtime bar, the value of the counter2 variable increments by four instead of one on each historical bar after the first:

For more detailed information about this historical behavior, see the [Executions on historical bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page.

Notice

Saving data to [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables is often helpful for various types of calculations that require information from realtime intrabar updates, such as tracking the temporary states of a metric, analyzing value fluctuations within a bar, counting script executions, and more. However, we recommend exercising caution and inspecting your scripts carefully when using the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword in variable declarations, because it can easily cause repainting.

## ​varip​ (cont. 11)

After a script reloads across a dataset, all elapsed realtime bars from the former script run become historical bars, which do not contain any of the temporary data from past realtime ticks. Therefore, a script that uses a variable declared using [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) might yield different results after reloading, especially if the variable’s associated data changes while a realtime bar is open. Depending on how the script uses the variable, this behavior can impact the script’s [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), [strategy reports](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), or overall logic. To see this behavior in action, reload any of the above scripts in this section after running them on realtime bars.

For advanced details about this behavior, as well as the events that cause a script to reload, refer to the [Events that trigger script executions](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page. For general information about the different types of repainting behaviors in Pine and their causes, refer to the [Repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) page.

[

Previous

#### Declaration statements](/pine-script-docs/language/declaration-statements)[

Next

#### Operators](/pine-script-docs/language/operators)

## On this page[

- Introduction](#introduction)[
- Single-variable declarations](#single-variable-declarations)[
- Tuple declarations](#tuple-declarations)[
- Using an underscore as an identifier](#using-an-underscore-as-an-identifier)[
- Declaring qualified types](#declaring-qualified-types)[
- Type keywords](#type-keywords)[
- Qualifier keywords](#qualifier-keywords)[
- Variable reassignment](#variable-reassignment)[
- Scopes](#scopes)[
- Shadowing](#shadowing)[
- Declaration modes](#declaration-modes)[
- Default](#default)[
- var](#var)[
- varip](#varip)
