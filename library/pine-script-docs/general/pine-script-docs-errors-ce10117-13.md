---
title: "pine-script-docs errors--CE10117: Shortening or removing constant strings"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Shortening or removing constant strings."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-14.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Shortening or removing constant strings.

## Shortening or removing constant strings

As explained in the section [Shrinking or removing embedded data](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) above, the compiler embeds constant values, including [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md), into a script’s IL translation where possible. Consequently, using lengthy constant strings in a script can significantly increase the size of the compiled code, especially if the script passes the strings as multiple arguments in function calls.

If a script with lengthy or multiple constant strings causes the “too many tokens” error, try any of the following to reduce the script’s compiled size:
- Remove all lengthy constant strings that the script’s logic does not absolutely require, and try to reduce the length of all others.
- Avoid using a long constant string for multiple arguments in function calls. Each instance of the argument’s value is inlined at the call site when possible. Therefore, using the value for multiple arguments can multiply its effect on the compiled code’s size.
- Check for repetitive expressions that use the same constant string. If possible, replace the repeated expressions with a single expression that executes in a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md). For instance, if the script contains multiple [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) calls with the same formatting string, replace them with a loop that executes a single [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) call multiple times.
- Shorten the titles of [enum](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md) members used by the script’s logic. The titles of enum members are embedded into parts of the code that require their values. By default, the title of each member is the “const string” representation of its name. Therefore, if an enum member does not have a specified title, shorten the member’s name or assign it a short title.

## Shortening or removing constant strings (cont. 1)

- If the script requires a specific lengthy string, but does not require it to be a constant, create a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) that returns a “simple” or “series” version of the value, or the ID of a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that contains the value, then export the function from a separate [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md). See the [Splitting the script into parts](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) section to learn more.

## Replacing unrolled statements with loops

Loop unrolling is a common technique in which the programmer writes a set of repetitive statements and expressions to perform a sequence of calculations without a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md). This technique can marginally improve a script’s runtime in some cases. However, each instance of repeated code that the compiler cannot reduce adds tokens to the script’s IL translation. Consequently, writing several pieces of unrolled code can impact the size of a compiled script.

Therefore, if a script contains multiple unrolled statements or expressions, defining an equivalent, concise loop to execute the necessary calculations can help reduce the script’s compiled size.

For example, the following script calculates the number of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values that are greater than the current value over the past 50 bars. The script calculates the value using 50 written statements that perform the same operations using different values. All of the statements are unique and cannot be reduced by the compiler. Therefore, each one adds tokens to the script’s IL translation:
