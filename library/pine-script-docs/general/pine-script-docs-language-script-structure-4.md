---
title: "Script structure: Line wrapping (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/script-structure
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Script structure: Line wrapping (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure-5.md
---

# Script structure

> Source: https://www.tradingview.com/pine-script-docs/language/script-structure · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Script structure: Line wrapping (cont. 2).

## Line wrapping (cont. 2)

```
upDown(float s) =>
    // These lines are indented by four spaces relative to the `upDown()` function header to belong to its local scope.
    var int ud = 0
    bool isEqual   = s == s[1]
    bool isGrowing = s > s[1]
    // Within the local block, this statement wraps across multiple lines, where each line uses
    // an indentation length that is larger than the indentation that signifies the local block's scope.
    ud := isEqual ?
           0 :
           isGrowing ?
               (ud <= 0 ?
                    1 :
                    ud + 1) :
               (ud >= 0 ?
                    -1 :
                    ud - 1)
```

Scripts can also create line-wrapped expressions by using [multiline strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md). A multiline string, enclosed by three pairs of quotation marks (e.g., """...""") or apostrophes (e.g., '''...'''), can occupy multiple lines in the Pine Editor, where each part of the code between the """ or ''' delimiters represents literal text. If an expression uses a string spanning multiple lines as an operand or argument, Pine still treats that expression as part of a single line of code. For example:

```
//@version=6
indicator("Line wrapping with multiline strings demo", overlay = true)

//@variable A string indicating whether the bar is rising, falling, or neutral.
//          The strings in the ternary operations span multiple visible lines, but the entire expression is
//          considered part of a single line.
string labelText = close > open ? """
Bar is rising.
""" : close < open ? """
Bar is falling.
""" : """
Bar is neutral.
"""

// Draw a label to display the text from the current `labelText` string.
label.new(bar_index, close, labelText)
```

## Line wrapping (cont. 3)

Note that:
- A multiline string treats all characters between the """ or ''' delimiters as literal text, including the leading spaces on each visible code line. If a line in a multiline string definition is indented by any number of spaces, relative to column 0 in the Pine Editor, the line in the resulting string also includes that indentation.

## Compiler annotations

Compiler annotations are [comments](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) that issue special instructions for a script:
- //@version= specifies the PineScript version that the compiler will use. The number in this annotation should not be confused with the script's version number, which updates on every saved change to the code.
- //@description sets a custom description for scripts that use the [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) declaration statement.
- //@function, //@param and //@returns add custom descriptions for a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), its parameters, and its result when placed above the function declaration.
- //@type adds a custom description for a [user-defined type (UDT)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) when placed above the type declaration.
- //@enum adds a custom description for an [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) when placed above the enum declaration.
- //@field adds a custom description for the field of a [user-defined type (UDT)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or an [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) when placed above the type or enum declaration.
- //@variable adds a custom description for a variable when placed above its declaration.
- //@strategy_alert_message provides a default message for strategy scripts to pre-fill the “Message” field in the alert creation dialog.

The Pine Editor also features two specialized annotations, //#region and //#endregion, that create collapsible code regions. Clicking the dropdown arrow next to a //#region line collapses all the code between that line and the nearest //#endregion annotation below it.
