---
title: "Declaration statements"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-2.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements.

## Introduction

In Pine Script®, a declaration statement is a mandatory function call that declares the script’s type and its properties at compile time. The available declaration functions are [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), and [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library). Each type of script has different capabilities and behaviors, the compiler uses different rules to compile them, and Pine’s runtime system also [executes](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) them differently.

Every script must include exactly one declaration statement, and that statement must be in the script’s [global scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md). Our [style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) recommends placing the statement directly below the //@version= [compiler annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) at the top of the source code. For example:

```
//@version=6
indicator("My script") // Declares that the script is an indicator named "My script" with default properties.

// Plot the `close` series across the chart.
plot(close)
```

The parameters of a declaration statement define various script-wide properties and default behaviors. Only the title parameter, which sets the script’s main title, requires an argument. Supplying arguments to any other parameters is optional. Note that all parameters in each declaration statement require arguments qualified as “const”. They cannot accept values with the “input”, “simple”, or “series” [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

## Introduction (cont. 1)

The [indicator()](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md), [strategy()](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md), and [library()](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) sections below explain the parameters available for each declaration statement and how they affect a script, as well as various unique characteristics of each script type.

TipThe Pine Editor displays the [Reference Manual](https://www.tradingview.com/pine-script-reference/v6/) documentation for a declaration function and its parameters in a pop-up window as the user types the statement. To view the complete Reference Manual entry from inside the editor, press the CTRL or CMD key and click the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), or [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) identifier.

## ​indicator()​

The [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function declares that the script is an indicator. Indicators perform calculations across a dataset to generate [visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), or [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md). They are the most common type of scripts in Pine.

The built-in [Relative Strength Index (RSI)](https://www.tradingview.com/support/solutions/43000502338/) script is an example of an indicator. It calculates the RSI of a specified source series and plots the result in a separate pane. It can also plot a smoothed RSI, display divergence signals, and generate divergence alerts.
