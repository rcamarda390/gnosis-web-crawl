---
title: "Limitations: Variables per scope"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/limitations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Limitations: Variables per scope."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-10.md
---

# Limitations

> Source: https://www.tradingview.com/pine-script-docs/writing/limitations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Limitations: Variables per scope.

## Variables per scope

Scripts can contain up to 1,000 variables in each of its scopes. Pine scripts always contain one global scope, represented by non-indented code, and they may contain zero or more local scopes. Local scopes are sections of indented code representing procedures executed within [functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), as well as [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if), [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch), [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for), [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in), and [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) structures, which allow for one or more local blocks. Each local block counts as one local scope.

The branches of a conditional expression using the [?:](https://www.tradingview.com/pine-script-reference/v6/#op_%7Bquestion%7D%7Bcolon%7D) ternary operator do not count as local blocks.

## Compilation request size

The size of the compilation request for a script cannot exceed 5MB. The compilation request is all of the information that is sent to the compiler. This information comprises the script itself and any libraries the script imports.

Unlike the limit for compiled tokens, the request size limit includes unused parts of code. This is because the script is not compiled yet, so any unused code has not yet been optimized out.

To reduce the compilation request size, you can:
- Reduce the size of the script by optimizing the code.
- Reduce the number of script inputs (script inputs are counted separately).
- Remove any imported libraries that are not needed.
- Use smaller libraries. The entire library is sent for compilation, regardless of which functions are called.

## Collections

Pine Script collections ([arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md)) can have a maximum of 100,000 elements. Each key-value pair in a map contains two elements, meaning [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) can contain a maximum of 50,000 key-value pairs.

## Maximum bars back

References to past values using the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) are dependent on the size of the [historical buffer](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) maintained by the Pine Script runtime, which is limited to a maximum of 5000 bars for most series. Some built-in series like [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) have larger historical buffers that can reference up to 10,000 bars.

If a script references values beyond the historical buffer’s limit, it causes a runtime error. For more information about this error, refer to [this section](https://www.tradingview.com/pine-script-docs/error-messages/#the-requested-historical-offset-x-is-beyond-the-historical-buffers-limit-y) of the [Error messages](https://www.tradingview.com/pine-script-docs/error-messages/) page, which discusses the historical buffer and how to change its size using either the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function or the max_bars_back parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

Drawings using [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_index) can be positioned a maximum of 10,000 bars in the past.
