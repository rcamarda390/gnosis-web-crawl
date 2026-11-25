---
title: "Limitations: Compiled tokens"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/limitations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Limitations: Compiled tokens."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-9.md
---

# Limitations

> Source: https://www.tradingview.com/pine-script-docs/writing/limitations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Limitations: Compiled tokens.

## Compiled tokens

Pine Script is a compiled language optimized for efficient, repeated script execution. When a user saves a script or applies it to a dataset, the compiler translates the Pine Script code into a tokenized intermediate language (IL), then generates the final compiled code from the script’s IL form. Using an IL representation enables the compiler to perform multiple transformations to optimize the script’s structure. The compiler measures the size of a script based on the number of tokens in the script’s IL form after transformations. It does not measure size as the number of characters or lines in the written source code.

The IL form of each indicator, strategy, and library script can contain a maximum of 100,256 tokens. Libraries are compiled separately from the scripts that import them. In other words, code imported from a library does not directly affect a script’s compiled size. However, the total size of all libraries that a script imports cannot exceed 1 million tokens. There is no direct way to inspect a script’s IL form or its size if the script compiles successfully. The only time that a script’s size is visible is when it exeeds the size limit.

In most cases, the compiled size of a script will likely not reach the token limit. However, if it does, there are several techniques that can help reduce the size, including reducing embedded data, shortening or removing large constant [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md), replacing repetitive statements with [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) or concise function calls, splitting logic into multiple scripts, and moving code into separate [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md).

## Compiled tokens (cont. 1)

It’s important to note that, due to the compiler’s automatic optimizations, several types of manual code changes have little to no effect on a compiled script’s size. For instance, the compiler automatically discards any unused code that does not affect the script’s [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md), [drawings](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), or other outputs. Manually removing unused code thus has zero impact on the tokens in a script’s IL form. Refer to the [Compiled script contains too many tokens](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) error page to learn more about how code changes affect a script’s compiled size, as well as how to reduce the size if it reaches the token limits.

The following example demonstrates how the compiler omits unused code, and why removing such code manually does not affect a script’s size. The script below declares a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and a [user-defined method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), then creates a simple sequence of calculations:

```
//@version=6
indicator("My Script")
plot(close)

type myType
    float field = 10.0

method m(array<myType> a, myType v) =>
    a.push(v)

var arr = array.new<myType>()
arr.push(myType.new(25))
arr.m(myType.new())
```

Although the above script contains multiple pieces of code, most of it does not contribute to the script’s outputs. The only part of the script that produces an output is the plot(close) call. The compiler recognizes that the rest of the code is unused and excludes it from the script’s IL translation. Therefore, the compiled form of the script is identical to that of the script below:

```
//@version=6
indicator("My Script")
plot(close)
```
