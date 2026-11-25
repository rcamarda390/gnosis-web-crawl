---
title: "Declaration statements: ​calc_bars_count​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​calc_bars_count​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-13.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​calc_bars_count​ (cont. 1).

## ​calc_bars_count​ (cont. 1)

NoteLimiting the bars on which a script can execute with the calc_bars_count parameter also limits the data points available for [history-referencing](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) operations and bar indexing. A script treats the first bar on which it executes as the earliest bar in the dataset, with a [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value of 0, even if earlier bars are otherwise available from the data feed. Therefore, [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operations cannot retrieve data from bars before the first bar determined by the calc_bars_count argument.

## ​dynamic_requests​

The dynamic_requests parameter of the declaration statement specifies whether the script can use request.*() function calls to execute [dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md). If the value is true (default), the script can:
- Include calls to request.*() functions inside the [local scopes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and in the operands of conditional expressions.
- Use [“series” arguments](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) that vary across bars to specify the ticker identifier, timeframe, and other settings of a request.*() call.
- Execute [nested requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md), where one request.*() call evaluates another inside its context.

If the value is false, the script is more limited in how it can use request.*() functions:
- All request.*() calls must execute in the script’s global scope, and outside the conditional operands of [ternary](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or [and](https://www.tradingview.com/pine-script-reference/v6/#kw_and)/[or](https://www.tradingview.com/pine-script-reference/v6/#kw_or) operations.
- All request.*() parameters except for expression require arguments with the “simple” [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or a weaker qualifier, meaning their values cannot change across bars.
- A request.*() call whose expression argument depends on another request.*() call cannot evaluate the other call within its context.

## ​dynamic_requests​ (cont. 1)

The following example script calculates a [weighted moving average (WMA)](https://www.tradingview.com/support/solutions/43000594680-weighted-moving-average/) of [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2) values over a specified number of chart bars. It also uses a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call within an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure to optionally calculate the latest confirmed WMA on a specified higher timeframe. The script can use the request inside the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure because the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement’s dynamic_requests argument is true:
