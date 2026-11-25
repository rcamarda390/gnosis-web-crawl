---
title: "Variable declarations: ​var​ (cont. 11)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​var​ (cont. 11)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-31.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-33.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​var​ (cont. 11).

## ​var​ (cont. 11)

As shown below, the final value of the local1 variable on each bar is 1, whereas the value of the local2 variable is 5. This difference occurs because the script reinitializes the local1 variable to hold 0 on every loop iteration, so the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operation on that variable consistently sets the value to 1. In contrast, the local2 variable remains initialized after the first loop iteration. Therefore, the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operation on that variable consistently increases the assigned value. The variable stores a value of 1 on the first iteration, 2 on the second iteration, and so on until it reaches the final value of 5 on the last iteration:

Note that:
- As demonstrated by the previous example, even local variables declared with [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) persist across bars. Therefore, if we remove the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement that reassigns 0 to the local2 variable, that variable’s value consistently increases by five on each bar.

## ​varip​

A variable declaration that includes the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword creates a variable that persists across every tick. The variable becomes permanently initialized after the first execution of its [scope](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), even if that execution occurs before a bar’s closing tick. From that point onward, all changes to the variable’s data persist, even those that occur during script executions on an open bar. The “ip” in the keyword stands for “intrabar persist”, as the value or reference stored by the variable persists across every update within each bar until the script explicitly [reassigns](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) the variable.

The [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword is compatible with variables that store only specific types of data, including the following:
- Values of any [fundamental type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) (“int”, “float”, “bool”, “color”, or “string”).
- Members of [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- IDs of the [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint), or [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) type.
- The IDs for [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
