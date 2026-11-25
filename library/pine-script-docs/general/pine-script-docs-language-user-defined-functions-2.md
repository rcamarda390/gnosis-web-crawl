---
title: "User-defined functions: Structure and syntax"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Structure and syntax."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-3.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Structure and syntax.

## Structure and syntax

A function definition can occupy a single line of code or multiple lines, depending on the expressions and statements that the function requires. The single-line and multiline formats are similar, with the key difference being the placement of the function’s body.

Single-line functions define their header and body on the same line of code:

```

<functionHeader> => <functionBody>
```

In contrast, multiline functions define the body on separate lines of code following the header. The code block following the header line has an indentation of four spaces or a single tab:

```

<functionHeader> =>

    <functionBody>
```

Both formats use the following syntax for defining the function’s header:

```

[export ]<functionName>([[[paramQualifier ]<paramType> ]<paramName>[ = defaultValue], …]) =>
```

## Structure and syntax (cont. 1)

Where:
- All parts within square brackets ([]) represent optional syntax, and all parts within angle brackets (<>) represent required syntax.
- [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) is the optional keyword for exporting the function from a library, enabling its use in other scripts. See the [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) page to learn more.
- functionName is the function’s identifier (name). The script calls the function by referencing this identifier, followed by parentheses.
- paramName is the identifier for a declared parameter. The script can supply a specific argument (value or reference) to the parameter in each function call. A function header can contain zero or more parameter declarations.
- defaultValue is the parameter’s default argument. If not specified, each call to the function requires an argument for the parameter. Otherwise, supplying an argument is optional.
- paramQualifier and paramType are qualifier and type keywords, which together specify the parameter’s [qualified type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Using these keywords is optional in most cases. If the declaration does not include them, the compiler determines the parameter’s type information automatically. See the [Declaring parameter types](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section to learn more.

TipProgrammers can also place the [method](https://www.tradingview.com/pine-script-reference/v6/#kw_method) keyword immediately before a function’s name to declare the function as a method for a specific type. All methods must include at least one parameter, and the first parameter requires a declared type. Refer to the [Methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) page for more information.

Below is an example of a simple function header. The header declares that the function’s name is myFunction, and that the function has two parameters named param1 and param2:

## Structure and syntax (cont. 2)

```
myFunction(param1, param2) =>
```

Note that:
- Neither parameter has a default argument. Therefore, the script must supply arguments to these parameters in every myFunction() call.
- Because the function’s parameters do not include [type keywords](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), they inherit the same qualified type as their argument in each separate call.

The following two sections explain the body structure of single-line and multiline functions.
