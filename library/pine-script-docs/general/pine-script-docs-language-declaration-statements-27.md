---
title: "Declaration statements: ​library()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​library()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-28.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​library()​ (cont. 2).

## ​library()​ (cont. 2)

The [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) function’s signature is as follows:

```

library(title, overlay, dynamic_requests) → void
```

The overlay parameter behaves the same as that of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) and [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statements. Refer to the [overlay, scale, and behind_chart](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) section above for information about this parameter.

The title and dynamic_requests parameters are also common to the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) and [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) functions. However, they have some unique characteristics in libraries, as explained in the sections below.

## ​title​

The title parameter of the [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) declaration statement specifies the library’s unique name, which other scripts reference to import and use the library’s code. For example, if a userName user [publishes](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) a library that uses "foo" as the title argument, another script imports version 1 of the library using the following [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) statement:

```
// Imports version 1 of the `foo` library from the `userName` user.
import userName/foo/1
```

The script can then use the library’s defined title (or a specified alias) similarly to a namespace to access the imported components. For example, if the library exports a function named bar(), the script that imports the library references the library’s title using dot notation when calling the function:

```
// Calls the `bar()` function from the `foo` library and assigns the result to a variable.
result = foo.bar()
```

Because a library’s title behaves as a code identifier in other scripts, the title argument must follow identifier naming rules. The “string” argument can contain ASCII letters (a-z and A-Z), numeric digits (0-9), and underscores (_). The argument cannot be an empty string, cannot contain spaces or special characters, and cannot start with a numeric digit. Special characters include any of the following:
- Basic punctuation, including periods (.), commas (,), quotation marks ("), apostrophes ('), exclamation points (!), etc.
- Symbols that scripts use for syntax, such as parentheses (( )), square brackets ([ ]), plus signs (+), hyphens (-), asterisks (*), slashes (/), and percent signs (%).
- Currency symbols, such as $ or €.
- Non-ASCII letters and digits, such as the Unicode character 𝖠 (U+1D5A0).
- Other Unicode characters, such as emoji or special-purpose symbols.

## ​title​ (cont. 1)

For example, a string such as "Library_for_14_day_averages" is a valid title argument for the [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) declaration statement, but an argument such as "Library for 14-day averages" causes a compilation error.

NoteWhen [preparing a publication](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) for a library, the title argument appears as the suggested title in the “Publish script” window. Programmers can specify a custom title for the publication if they wish. However, to import the library in another script, the [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) statement requires the title argument defined in the library’s declaration statement, not the publication’s custom title. Therefore, we recommend using the title argument as the title of a library publication for consistency.

If a user applies the library directly to their chart, the title argument’s text appears as the display name in all relevant chart locations, including the script’s status line, the data window, and the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane.
