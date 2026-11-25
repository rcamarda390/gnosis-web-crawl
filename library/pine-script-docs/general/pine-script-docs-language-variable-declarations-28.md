---
title: "Variable declarations: ​var​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​var​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-29.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​var​ (cont. 2).

## ​var​ (cont. 2)

The data associated with a variable declared using [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) can change during executions that occur before a bar’s closing tick, including those on the ticks of an open realtime bar. However, such changes are temporary. Pine’s rollback process reverts the variable and its data to their last confirmed states, as of the previous bar’s close, before executing on the current bar again. Only the final changes to the variable’s data on the bar’s closing tick persist across subsequent bars. See the [Realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page to learn more.

To create a variable that preserves changes across every tick, not just every closing tick, use the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword instead of [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) in the declaration. See the [varip](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section below for more information.

The [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword is often helpful when working with instances of [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), such as [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md). Drawing objects automatically persist across bars until deleted by the runtime system or calls to the built-in *.delete() functions, even if a script does not assign their IDs to variables. However, using [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variables to directly store drawing IDs, or the data that the drawings require, often makes them simpler to manage across bars. Additionally, it helps promote runtime efficiency.

## ​var​ (cont. 3)

For example, the script below draws a line from the open to the close of each daily period on the chart. It uses [ta.valuewhen()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.valuewhen) calls to calculate the opening time and price values for the current period, and assigns those values to variables. On historical bars, the script creates a new line using [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) and initializes a currLine variable with the returned ID when a new period starts. On realtime bars where the current period is open, the script retrieves the last [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) ID saved by the variable (currLine[1]), deletes the referenced line with a call to [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete), and then creates a new line to follow the latest price.

This code is not the most efficient way to achieve the intended result, because it uses [ta.valuewhen()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.valuewhen) to calculate values that the script does not require on every bar, and it deletes and redraws lines on the last bar rather than using line.set*() functions to modify the latest line:
