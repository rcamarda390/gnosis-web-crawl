---
title: "Style guide"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/style-guide
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Style guide."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide-2.md
---

# Style guide

> Source: https://www.tradingview.com/pine-script-docs/writing/style-guide · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Style guide.

## Introduction

This style guide provides recommendations on how to name variables and organize your Pine scripts in a standard way that works well. Scripts that follow our best practices will be easier to read, understand and maintain.

You can see scripts using these guidelines published from the [TradingView](https://www.tradingview.com/u/TradingView/#published-scripts) and [PineCoders](https://www.tradingview.com/u/PineCoders/#published-scripts) accounts on the platform.

## Naming Conventions

We recommend the use of:
- camelCase for all identifiers, i.e., variable or function names: ma, maFast, maLengthInput, maColor, roundedOHLC(), pivotHi().
- All caps SNAKE_CASE for constants: BULL_COLOR, BEAR_COLOR, MAX_LOOKBACK.
- The use of qualifying suffixes when it provides valuable clues about the type or provenance of a variable: maShowInput, bearColor, bearColorInput, volumesArray, maPlotID, resultsTable, levelsColorArray.

## Script organization

The Pine Script® compiler is quite forgiving of the positioning of specific statements or the version [compiler annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) in the script. While other arrangements are syntactically correct, this is how we recommend organizing scripts:

```

<license>

<version>

<declaration_statement>

<import_statements>

<constant_declarations>

<inputs>

<function_declarations>

<calculations>

<strategy_calls>

<visuals>

<alerts>
```

## <license>

If you publish your open-source scripts publicly on TradingView (scripts can also be published privately), your open-source code is by default protected by the Mozilla license. You may choose any other license you prefer.

The reuse of code from those scripts is governed by our [House Rules on Script Publishing](https://www.tradingview.com/support/solutions/43000590599) which preempt the author's license.

The standard license comments appearing at the beginning of scripts are:

```
// This source code is subject to the terms of the Mozilla Public License 2.0 at https://mozilla.org/MPL/2.0/
// © username
```

## <version>

This is the [compiler annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) defining the version of Pine Script the script will use. If none is present, v1 is used. For v6, use:

```
//@version=6
```

## <declaration_statement>

This is the mandatory declaration statement which defines the type of your script. It must be a call to either [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), or [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library).

## <import_statements>

If your script uses one or more Pine Script [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md), your [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) statements belong here.

## <constant_declarations>

Scripts can declare variables qualified as “const”, i.e., ones referencing a constant value.

We refer to variables as “constants” when they meet these criteria:
- Their declaration uses the optional const keyword (see our User Manual's section on [type qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) for more information).
- They are initialized using a literal (e.g., 100 or "AAPL") or a built-in qualified as “const” (e.g., color.green).
- Their value does not change during the script's execution.

We use SNAKE_CASE to name these variables and group their declaration near the top of the script. For example:
