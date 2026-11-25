---
title: "pine-script-docs errors--CE10117: Removing whitespaces and merging code lines (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Removing whitespaces and merging code lines (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-4.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Removing whitespaces and merging code lines (cont. 1).

## Removing whitespaces and merging code lines (cont. 1)

```
//@version=6
indicator("Removing whitespaces and merging code lines demo",overlay=true)
int lengthInput1=input.int(14,"Fast MA length",minval=2),int lengthInput2=input.int(28,"Slow MA length",minval=2)
float ma1=ta.sma(close,lengthInput1),float ma2=ta.sma(close,lengthInput2)
bool condition=ma1>ma2 and ma1>ma1[1] and ma2>ma2[1],plot(ma1,"Fast MA",color.orange),plot(ma2,"Slow MA",color.purple)
bgcolor(condition?color.new(color.green,80):na,title="Condition highlight")
```

Note that:
- Automatic whitespace removal does not apply to [literal strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md), because each character in a string is part of the saved value. The values of literal strings and other “string” constants are embedded directly into a script’s IL translation and do affect the total size. See the [Shortening or removing constant strings](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) section below to learn more.

## Changing code identifiers

When the compiler translates a script to an IL form, it automatically replaces the identifiers (names) of [declared variables](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), function parameters, [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and type fields with compact internal identifiers based on the code’s structure. These identifiers do not vary with the variable, function, and type names specified by the programmer in the source code. Therefore, changing identifiers in a script does not affect the script’s compiled size.

Similarly, named arguments in function calls (e.g., f(x = 1)) are automatically converted to positional arguments (e.g., f(1)) when possible. Therefore, manually converting named arguments to positional arguments typically has little to no effect on the compiled code’s size.

The following example script contains a user-defined function with multiple verbose identifiers in its signature and body. The script calls this function and the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function using named arguments. It also declares multiple variables with lengthy identifiers:
