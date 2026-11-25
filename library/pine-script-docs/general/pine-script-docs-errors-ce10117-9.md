---
title: "pine-script-docs errors--CE10117: Effective techniques to reduce script size"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Effective techniques to reduce script size."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-10.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Effective techniques to reduce script size.

## Effective techniques to reduce script size

The following sections list some of the most common types of code changes that can help meaningfully reduce the size of a compiled script. These techniques are effective because they involve code revisions that the compiler cannot perform automatically during translation. The techniques covered below include the following:
- [Shrinking or removing embedded data](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Shortening or removing constant strings](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Replacing unrolled statements with loops](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Encapsulating code in functions](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Replacing custom code with built-ins](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Splitting the script into parts](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)

## Shrinking or removing embedded data

One of the most common causes of the “too many tokens” error is a large quantity of embedded data in the translated code. A typical cause of large embedded data is the use of numerous constant values in calls to functions that support arbitrary numbers of arguments, such as [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from).

The Pine Script compiler embeds every literal “int”, “float”, “bool”, and “string” value used in a source code into the script’s IL translation. Likewise, it automatically evaluates constant expressions of these types, then embeds their results in the translated code to prevent recalculation at runtime. Additionally, if a script uses constant variables or expressions in function or method calls, the compiler inlines their values directly into each call site.

Therefore, hard-coding numerous constants into a script can significantly increase its compiled size, especially if the script uses them as arguments in function calls. For instance, a single [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) call with thousands of constant arguments can consume the entire size budget on its own, depending on the saved values.

## Shrinking or removing embedded data (cont. 1)

To reduce the amount of embedded data in a compiled script:
- Swap large constants with concise expressions that compute the same values at runtime where possible.
- Replace function calls and other expressions that use long lists of constants with logic that yields equivalent results at runtime. For instance, rather than defining an [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) call with numerous constant arguments, create a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) that iteratively calculates the elements and inserts them into the [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) using functions such as [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set) or [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push).
- If using a lengthy function call or other expression with many hard-coded values is unavoidable, consider moving the call into a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and exporting that function from a separate [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md). See the [Splitting the script into parts](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) section to learn more.
