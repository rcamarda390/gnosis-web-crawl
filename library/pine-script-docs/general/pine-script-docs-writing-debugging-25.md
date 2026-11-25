---
title: "Debugging: Decomposing expressions (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Decomposing expressions (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-26.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Decomposing expressions (cont. 4).

## Decomposing expressions (cont. 4)

Note that:
- This script declares some extra variables on the same line, separated by commas, to reduce the number of lines added to the code.
- The script calls [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) only when [barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isconfirmed) is true, preventing unnecessary logs on the ticks of unconfirmed bars.
- All the placeholders with the number modifier in the [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call’s formatting string include the 0.00000 pattern, which forces the formatted numbers to always show five fractional digits. Refer to the [Formatting strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) section of the [Strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) page for more information.
- The Pine Logs pane displays up to 10,000 historical logs. To view earlier logs, add another condition to the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure that limits the [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call to specific bars. See the [Custom code filters](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section above for an example that restricts log.*() calls using [time inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md).

## Extracting data from local scopes

The scope of an identifier (e.g., a variable) refers to the part of a script where it is defined and accessible during the script’s execution.

All identifiers declared outside [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), or [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) declarations belong to the global scope. Identifiers in the global scope are accessible to most inner (local) scopes after declaration. Every Pine script has exactly one global scope.

All user-defined functions, methods, loops, and conditional structures in a script create unique, separate local scopes. All identifiers within a local scope belong exclusively to that scope, meaning their values or references are inaccessible to any outer or containing scope.

A common practice when debugging variables declared in a local scope is to extract their data to an outer scope or the global scope, making it usable in debugging outputs with different scope requirements.

The following sections explain techniques for extracting data from local scopes using [return expressions](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) and [reference types](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md). We demonstrate these techniques on the following script, which contains a customMA() function that calculates a custom adaptive moving average of a source series based on the distance from its current value to its 25th and 75th percentiles over length bars. The script contains a local function scope, and a nested block scope from the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure that sets the outerRange value:
