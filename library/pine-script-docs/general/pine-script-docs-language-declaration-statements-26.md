---
title: "Declaration statements: ​library()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​library()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-27.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​library()​.

## ​library()​

The [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) function declares that the script is a library. [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) export reusable [functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), or [constant variables](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Libraries can also include non-exported code to demonstrate how they work and how to use them. Indicators, strategies, and other libraries can use the [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) keyword to import a [published](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) library’s exported code components. Importing components from libraries often helps programmers streamline script creation and simplify source code.

The [VisibleChart](https://www.tradingview.com/script/j7vCseM2-VisibleChart/) publication from [PineCoders](https://www.tradingview.com/u/PineCoders/#published-scripts) is an example of a library. It exports functions that perform calculations on the chart’s visible bars. The example script in the FAQ entry [Can I create an indicator that plots like the built-in Volume or Volume Profile indicators](by-subject/pine-script-docs/general/pine-script-docs-faq-indicators.md) demonstrates how scripts can import and use functions from this library.

## ​library()​ (cont. 1)

Because the primary purpose of a library is to export components for other scripts, they have multiple unique characteristics, including the following:
- Libraries are the only scripts that can use the [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) keyword.
- Libraries cannot directly create alert triggers, but they can export custom functions that contain [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls. Indicators and strategies can use the alert triggers from calls to those functions.
- A library’s title acts similarly to a namespace identifier when another script imports the library. Therefore, unlike indicators and strategies, libraries must follow [identifier](by-subject/pine-script-docs/general/pine-script-docs-language-identifiers.md) naming rules in their titles.
- [User-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and methods exported by libraries must prefix each declared parameter with a [type keyword](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md).
- The example code of a library executes similarly to an indicator. When applied to a chart, the code executes once per bar on historical bars and once per tick on [realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md).
- Libraries use default indicator properties when their code executes on a chart. The declaration statement of a library does not include parameters for setting decimal precision, plot formatting, scales, drawing limits, or other script properties.
- Unlike indicators, libraries can use the available strategy.* built-ins. However, unlike strategies, a library’s example code does not display trade markers on the chart or generate a strategy report.
- For a library to compile, it must use the [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) keyword to export at least one function, method, enum, UDT, or “const” variable.
