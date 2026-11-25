---
title: "Variable declarations: Introduction (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Introduction (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-4.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Introduction (cont. 4).

## Introduction (cont. 4)

- If a variable in a nested scope has the same name as one in an outer scope, that variable [shadows](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) the outer scope’s variable. In other words, the script cannot access the outer scope’s variable in any part of the nested scope following the inner variable’s declaration.
- By default, a script declares and initializes a variable anew during each execution of its scope. However, a single-variable declaration can include the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword to set an alternative [declaration mode](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), causing the variable and its data to persist across bars or ticks.

## Single-variable declarations

A single-variable declaration is a statement that creates one new variable, names it, and assigns it an initial value or reference. The statement can include keywords to specify the variable’s qualified type and declaration mode, or to export the variable. The syntax is as follows:

```

[export ][var |varip ][[qualifier ]<type> ]<identifier> = <expression>|<structure>
```

## Single-variable declarations (cont. 1)

Where:
- The | character represents OR, all parts enclosed in angle brackets (<>) represent required syntax, and all parts in square brackets ([]) represent optional syntax.
- [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) is the optional keyword for exporting the variable from a [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md), enabling its use in other scripts. Exporting is allowed only if the variable is of a [fundamental type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and the declaration includes the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword.
- [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) and [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) are optional keywords that cause the variable and its data to persist across bars or ticks. If the declaration does not include either keyword, the script reinitializes the variable during every execution of the variable’s [scope](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md). Refer to the [Declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section for more information.
- qualifier and type refer to keywords for specifying the variable’s [qualified type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). These keywords are usually optional. If the declaration does not include them, the variable’s assigned data determines its type information. See the [Declaring qualified types](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section to learn more.
- identifier is the variable’s name.
