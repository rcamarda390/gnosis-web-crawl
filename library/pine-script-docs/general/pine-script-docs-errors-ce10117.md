---
title: "pine-script-docs errors--CE10117"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-2.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117.

[User Manual](https://www.tradingview.com/pine-script-docs)/[Errors and warnings](by-subject/pine-script-docs/general/pine-script-docs-errors-overview.md)/CE10117

## Compiled code contains too many tokens

This compilation error indicates that a script’s compiled code is too large for the runtime system to execute.

Before a script executes on a dataset, it is compiled by the Pine Script compiler. During this process, the compiler translates the written source code into a tokenized intermediate language (IL), then generates the final compiled code from the script’s IL form. Translating a script into an IL representation enables the compiler to perform various internal transformations to optimize the script’s structure.

Pine Script limits the maximum size of each indicator, strategy, and library for resource efficiency. This limit applies to the total size of the script’s IL translation after optimization. It does not apply to the number of characters or code lines in the original written code. This behavior explains why one script might fail with the “too many tokens” error during compilation, while another with the same number of characters or lines compiles and runs successfully. It also explains why some kinds of manual code changes, such as removing comments or shortening variable names, do not affect the size of a compiled script.

NoteThere is no direct way to inspect the size of a script’s IL form if the script compiles successfully. The only time that the size is visible is when the “too many tokens” error occurs.

The maximum possible size of a script’s IL translation is 100,256 tokens. There are several ways to reduce a translated script’s size if it exceeds this limit, depending on the original script’s structure and the kinds of code it contains.

The sections on this page explain some of the typical optimizations that the compiler performs before measuring a translated script’s size, various types of manual code changes that have little to no effect on a script’s translation, and the most common techniques that can help reduce script size and resolve this error.

## Ineffective code changes

Before the compiler measures the size of a translated script, it performs several code transformations to eliminate unnecessary tokens and optimize the script’s structure. Because of these transformations, several types of source code changes a programmer might consider to resolve the “too many tokens” error have little to no impact on the size of the compiled code. Common types of ineffective code changes include the following:
- [Revising or removing comments](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Removing whitespaces and merging code lines](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Changing code identifiers](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Swapping constant expressions and values](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Reducing identical expressions and functions](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)
- [Removing unused code](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md)

The following sections explain why these common source code changes do not help resolve this error. To learn about code changes that can meaningfully reduce the size of a translated script, refer to the [Effective techniques to reduce script size](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) section below.
