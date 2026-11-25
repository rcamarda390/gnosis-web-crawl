---
title: "User-defined functions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-2.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions.

## Introduction

User-defined functions are functions written by programmers, as opposed to the [built-in functions](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) provided by Pine Script®. They help to encapsulate custom calculations that scripts perform conditionally or repeatedly, or to isolate logic in a single location for modularity and readability. Programmers often write functions to extend the capabilities of their scripts when no existing built-ins fit their needs.

A function definition consists of two main parts: a header and a body.

Header

The header declares the function’s signature, i.e., its name and parameters. A script calls the function by creating an expression containing the function’s name followed by parentheses (e.g., f()). If the function has declared parameters, calls to the function list arguments (values or references) for those parameters within the parentheses (e.g., f(x = 1)).

Body

The function’s body is the code that follows the header. Each call to the function performs the tasks defined by the expressions and statements in the function’s body.

Function definitions in Pine can use either of the following formats:
- [Single-line](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) format, where the function’s header and body occupy only one line of code. This format is best suited for defining compact functions containing only minimal statements or expressions.
- [Multiline](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) format, where the first line defines the function’s header, and all indented lines that follow define the function’s body. This format is optimal for functions that require [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), or multiple other statements.

## Introduction (cont. 1)

Programmers can define functions for use only in a specific script, or create library functions for use in other scripts. Refer to our [Style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) for recommendations on where to include function definitions in a source code. To learn more about library functions and their unique requirements, see the [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) page.

Regardless of format, location, or use, several common characteristics and [limitations](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) apply to every user-defined function, including the following:
- The function’s definition must be in the [global scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md). Programmers cannot define functions inside the body of another function or the local blocks of any other structure.
- The function cannot modify its declared parameters or any global variables.
- The function can include calls to most other functions within its body, but it cannot include calls to itself or to functions that must be called from the global scope.
- Each written call to the function must have consistent parameter [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and therefore consistent argument types, across all executions.
- Each call returns the result of evaluating the final statement or separate expression defined in the function’s body, and that result inherits the strongest [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) used in the call’s calculations. As with parameter types, the call’s returned types must be consistent across executions.
- Each written call to the function establishes a new scope from the function’s definition. The parameters, variables, and expressions created in that scope are unique and have an independent history; other calls to the function do not directly affect them.
