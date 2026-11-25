---
title: "Conditional structures"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/conditional-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Conditional structures."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-2.md
---

# Conditional structures

> Source: https://www.tradingview.com/pine-script-docs/language/conditional-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Conditional structures.

## Introduction

The conditional structures in Pine Script® are [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if), [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch), and [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once).

Scripts can use all of these structures for their side effects, i.e., the actions they perform, like reassigning values to variables, or calling functions. The [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) and [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structures can also return a value or a tuple which can then be assigned to a variable (or multiple variables in the case of tuples). The [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure cannot return a value.

Scripts can use an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if), [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch), or [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure inside the local scope of a loop, function, conditional structure, or other structure.

## Introduction (cont. 1)

Some Pine Script built-in functions are not callable from within the local blocks of conditional structures, including [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor), [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor), [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow), [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle), [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar), [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline), [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill), [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition), [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), and [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library).

This restriction does not entail their functionality cannot be controlled by conditions evaluated by your script — only that it cannot be done by including them in conditional structures. Note that while input*.() function calls are allowed in local blocks, their functionality is the same as if they were in the script’s global scope.

The local blocks in conditional structures must be indented by four spaces or a tab.
