---
title: "Functions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Functions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-2.md
---

# Functions

> Source: https://www.tradingview.com/pine-script-docs/faq/functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Functions.

## Can I use a variable length in functions?

Many [built-in](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) technical analysis (TA) functions have a length parameter, such as ta.sma(source, length). A majority of these functions can process “[series](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)” lengths, i.e., lengths that can change from bar to bar. Some functions, however, only accept “[simple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)” integer lengths, which must be known on bar zero and not change during the execution of the script.

Check the Reference Manual entry for a function to see what type of values a function can process.

Additional resources

For more advanced versions of functions that support “series” lengths, or for extra technical analysis tools explore the [ta library](https://www.tradingview.com/script/BICzyhq0-ta/) on the TradingView profile. This library offers a range of extended TA-related capabilities and custom implementations.

User-defined functions

For built-in functions that do not accept “series” lengths and for which the functionality is not available in the [ta library](https://www.tradingview.com/script/BICzyhq0-ta/), consider creating a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md).

## How can I calculate values depending on variable lengths that reset on a condition?

To calculate certain values that are dependent on varying lengths, which also reset under specific conditions, the [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) function can be useful. This function counts the number of bars since the last occurrence of a specified condition, automatically resetting the count each time this condition is met. There are, however, some considerations to take into account when using this function for this purpose.

Firstly, before the condition is met for the first time in a chart’s history, [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). This value is not usable as a length for functions and can cause errors, especially during execution on a chart’s early bars. For a more robust version, use [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) to replace the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) return of [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) with zero for early bars.

Secondly, when the condition is met, [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) returns zero for that bar, since zero bars have elapsed since the condition was last true.

Since lengths cannot be zero, it is necessary to add one to a returned value of zero, ensuring that the length is always at least one.
