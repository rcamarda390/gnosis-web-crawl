---
title: "User-defined functions: Qualifier keywords"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Qualifier keywords."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-10.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Qualifier keywords.

## Qualifier keywords

A qualifier keyword ([const](https://www.tradingview.com/pine-script-reference/v6/#type_const), [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple), or [series](https://www.tradingview.com/pine-script-reference/v6/#type_series)) preceding a [type keyword](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) in a parameter declaration specifies the parameter’s [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). The keyword also indicates when the argument for the parameter must be accessible, and whether that argument can change across bars:

const

The parameter has the “const” qualifier. Its argument must be available at compile time, and that argument cannot change during any execution. Only the parameters of non-exported functions can use the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword.

simple

The parameter has the “simple” qualifier. Its argument must be a “simple” value or a value with a weaker qualifier (“input” or “const”). The value cannot change after the first bar.

series

The parameter has the “series” qualifier. It can accept an argument with any type qualifier, because “series” is the highest one in Pine’s [qualifier hierarchy](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). The argument for the parameter in each function call can change on any execution.

NoteQualifier keywords affect only the parameters that accept [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). They do not affect those that accept [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Instances of reference types always have the “series” qualifier, regardless of how the script uses them. Therefore, all parameters of these types automatically inherit the “series” qualifier. See the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn more.

## Qualifier keywords (cont. 1)

Qualifier keywords are always optional in parameter declarations. If a declaration does not include a qualifier keyword, the compiler uses the following logic to assign a qualifier to the parameter:
- If the declaration does not include a type keyword, the compiler assigns the parameter the same qualifier and type as its argument in each written function call. For example, if the script passes a “const int” argument in one function call, the parameter of that call inherits the type “const int”. If it uses a “series float” value in another call to the function, the parameter of that call inherits the type “series float”.
- If the declaration does include a type keyword, the compiler first tests whether the parameter can use the “series” qualifier. If the function contains a call to another function in its body, and that call cannot accept a “series” value, the compiler then checks whether the “simple” qualifier works. If neither the “series” nor “simple” qualifier is compatible with the function’s calculations, a compilation error occurs.

To demonstrate these behaviors, let’s revisit the pass() function from the [Type keywords](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section. The function returns the value of its source parameter without additional calculations. If the parameter does not include any keywords in its declaration, its qualified type is that of its argument in each separate function call:

```
//@function Returns the value of the `source` argument without modification.
//          Each written call to the function can accept an argument of *any* type except for "void".
pass(source) =>
    source
```
