---
title: "Loops: Structure and syntax (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Structure and syntax (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-6.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Structure and syntax (cont. 2).

## Structure and syntax (cont. 2)

If a script initializes a variable with a loop’s result using the above syntax, and that [variable declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) includes the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword, the loop ends immediately after its first iteration, even if the header’s criteria allow more iterations.

To assign a loop’s result to a [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variable while enabling the loop to perform all required iterations, programmers can do either of the following:
- Declare the variable before the loop, then use the [reassignment operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) (:=) in the above syntax to update the variable.
- Move the loop into a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), then initialize the variable with the result of a call to that function.

## Scope

All code lines that a script executes within a loop must have an indentation of four spaces or a tab relative to the loop’s header. The indented lines following the header define the loop’s body. This code represents a local block, meaning that all the definitions within the body are accessible only during the loop’s execution. In other words, the code within the loop’s body is part of its local scope.

Scripts can modify and [reassign](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) most variables from outer scopes inside a loop. However, any variables declared within the loop’s body strictly belong to that loop’s local scope. A script cannot access a loop’s declared variables outside its local block.

Note that:
- Variables declared within a loop’s header are also part of the local scope. For instance, a script cannot use the counter variable in a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop anywhere but within the loop’s local block.

The body of any Pine loop statement can include [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and nested loop statements. When a loop includes nested structures, each structure within the body maintains a distinct local scope. For example, variables declared within an outer loop’s scope are accessible to an inner loop. However, any variables declared within the inner loop’s scope are not accessible to the outer loop.

The simple example below demonstrates how a loop’s local scope works. This script calls [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) within a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop on the last historical bar to draw [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) above lengthInput past bars. The color of each label depends on the labelColor variable declared within the loop’s local block, and each label’s location depends on the loop counter (i):
