---
title: "Loops"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-2.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops.

## Introduction

Loops are structures that repeatedly execute a block of statements based on specified criteria. They allow scripts to perform repetitive tasks without requiring duplicated lines of code. Pine Script® features three distinct loop types: [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [while](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and [for…in](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md).

Every loop structure in Pine Script consists of two main parts: a loop header and a loop body. The loop header determines the criteria under which the loop executes. The loop body is the indented block of code ([local block](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md)) that the script executes on each loop cycle (iteration) as long as the header’s conditions remain valid. See the [Common characteristics](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) section to learn more.

Understanding when and how to use loops is essential for making the most of the power of Pine Script. Inefficient or [unnecessary](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) usage of loops can lead to suboptimal runtime performance. However, effectively using loops [when necessary](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) enables scripts to perform a wide range of calculations that would otherwise be impractical or impossible without them.

## When loops are unnecessary

Pine’s [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) structure make loops unnecessary in many situations.

When a user adds a Pine script to a chart, it runs within the equivalent of a large loop, executing its code once on every historical bar and realtime tick in the available data. Scripts can access the values from the executions on previous bars with the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md), and calculated values can persist across executions when assigned to variables declared with the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keywords. These capabilities enable scripts to utilize bar-by-bar calculations to accomplish various tasks instead of relying on explicit loops.

In addition, several [built-ins](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md), such as those in the ta.* namespace, are internally optimized to eliminate the need to use loops for various calculations.

Let’s consider a simple example demonstrating unnecessary loop usage in Pine Script. To calculate the average [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) over a specified number of bars, newcomers to Pine may write a code like the following, which uses a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to calculate the sum of historical values over lengthInput bars and divides the result by the lengthInput:
