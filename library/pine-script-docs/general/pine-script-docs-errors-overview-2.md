---
title: "Overview: Error reference table (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Error reference table (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-overview.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/errors/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Error reference table (cont. 1).

## Error reference table (cont. 1)

| Error/warning code | Message | Solution |
| [CE10101](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10101.md) | The condition of the “X” statement must evaluate to a “bool” value. | Use only expressions that return values of the [“bool” type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) as the conditions in [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) and [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statements. |
| [CE10117](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) | Compiled code contains too many tokens | This error occurs if the compiled form of the script is too large. Typical fixes include reducing embedded data, shortening or removing constant [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md), replacing repetitive code with [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) or concise function calls, distributing logic across separate scripts, or moving code into [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md). |
| [CW10003](by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003.md) | The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope. | The function call might cause unintended results when executing inside a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) or loop because it relies on data from past bars. Move the call to the global scope, and outside conditional expressions, to ensure consistent history-based calculations. |
| [RE10139](by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md) | Memory limits exceeded. | There are multiple possible causes and solutions. A common cause is using request.*() calls to request large [collections](https://www.tradingview.com/pine-script-docs/language/collections/) of data across bars. The usual solution for that case is to optimize the requests to return collection IDs only when necessary. Consult the error page to learn more. |

## Error reference table (cont. 2)

| Error/warning code | Message | Solution |
| [CE10101](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10101.md) | The condition of the “X” statement must evaluate to a “bool” value. | Use only expressions that return values of the [“bool” type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) as the conditions in [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) and [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statements. |
| [RE10143](by-subject/pine-script-docs/general/pine-script-docs-errors-re10143.md) | The requested historical offset (X) is beyond the historical buffer’s limit (Y). | This error occurs if a script references the history of a variable or expression from too many bars back. A typical solution is to use the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function to specify how many past bars of data to include in the [historical buffer](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) for the referenced series. |

  [

Next

####  CE10101   ](/pine-script-docs/errors/CE10101)

## On this page[

- Introduction](#introduction)[
- Error reference table](#error-reference-table)
