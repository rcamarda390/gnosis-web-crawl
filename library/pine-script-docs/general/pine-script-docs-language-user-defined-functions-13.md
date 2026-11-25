---
title: "User-defined functions: Documenting functions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Documenting functions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-14.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Documenting functions.

## Documenting functions

Pine Script features [annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) that programmers can use to document a function, its parameters, and its result directly in the source code. Annotations are comments that issue special instructions to the compiler or the Pine Editor. The editor can display the formatted text from function annotations in a pop-up window as users work with the function in their code. Additionally, the “Publish script” window uses the text from function annotations to generate default descriptions for [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md).

To annotate a function, add comment lines containing valid annotation syntax directly above the function’s header. Each annotation comment must start with @, immediately followed by the keyword that indicates its purpose. Below is the syntax for all annotations that apply exclusively to function and [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) definitions:

//@function <description>

The [//@function](https://www.tradingview.com/pine-script-reference/v6/#an_@function) annotation defines the main description of the function or method. This annotation is where the programmer documents the function’s purpose and key behaviors. The Pine Editor displays the formatted description text in its pop-up window while the user hovers over the function’s name or writes a function call.

//@param <parameterName> <description>

The [//@param](https://www.tradingview.com/pine-script-reference/v6/#an_@function) annotation defines the description of a specific function parameter. The Pine Editor displays the description text beneath the parameter’s type in its pop-up window while the user writes an argument for that parameter in a function call.

## Documenting functions (cont. 1)

In this syntax, parameterName is the name of one of the function’s parameters. If the annotation does not include a parameter name, or if the specified name does not match one of the listed parameters, the annotation is ignored.

//@returns <description>

The [//@returns](https://www.tradingview.com/pine-script-reference/v6/#an_@returns) annotation defines the description of the function’s returned data. The Pine Editor displays the description text at the bottom of the pop-up window that appears while the user hovers over the function’s name.

NoteRedundant annotations are automatically ignored. If two or more //@function or //@returns annotations are above a function header, only the last one adds a description to the function or its return expression. If two or more //@param annotations above the header share the same parameter name, only the first one defines the corresponding parameter’s description.

The following code block defines a mixEMA() function, which calculates an EMA of a source series and then mixes the EMA with that series by a specified amount (mix). Above the function definition, we included //@function, //@param, and //@returns annotations to document its purpose, parameters, and result, respectively. Users can view the formatted text from these annotations by hovering over the mixEMA identifier in the Pine Editor or writing a mixEMA() function call:
