---
title: "Script structure: Line wrapping"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/script-structure
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Script structure: Line wrapping."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure-4.md
---

# Script structure

> Source: https://www.tradingview.com/pine-script-docs/language/script-structure · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Script structure: Line wrapping.

## Line wrapping

Scripts can use line wrapping to define a long single line of code across multiple lines. Generally, each wrapped line after the first can use any indentation length except multiples of four, because Pine uses four-space or tab indentations to define [local code blocks](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md).

For example, consider the following line of code:

```
float x = open + high + low + close
```

We can distribute any part of this single line of code across two or more lines. Within a wrapped statement or expression, the subsequent lines can use different indentation lengths, and can also include [comments](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) without disrupting the code:

```
float x = open +
  high +           // Indented by 2 spaces.
     low +         // Indented by 5 spaces.
          close    // Indented by 10 spaces.
```

If parts of a wrapped expression are enclosed in parentheses ( ), such as function calls or parameter declarations, the wrapped lines within the parentheses do not have any restriction on their indentation lengths. Therefore, those wrapped lines can use any indentation length including multiples of four.

For example, this script demonstrates various ways that expressions enclosed in parentheses can wrap across multiple lines:

## Line wrapping (cont. 1)

```
//@version=6
indicator("Line wrapping within parentheses demo")

// We can enclose operations in parentheses to wrap them across multiple lines using a four-space indentation.
float x = (open +
    high +
    low +
    close)

// We can wrap a long function call across two lines, for a minimal line wrapping style.
plot(ta.sma(close, 14), title = "Avg close", color = color.new(color.purple, 70), style = plot.style_area,
 force_overlay = true, display = display.all - display.status_line)     // Indented by one space.

// We can also wrap a long function call across multiple lines, each with different indentation lengths.
// The parentheses enclosing the wrapped lines can start and end on separate lines than the wrapped content.
plot(
 series = x, title = "Sum OHLC",                              // Indented by one space.
   color = (x >= x[1] ? color.green : color.red),             // Indented by three spaces.
    linewidth = 4,                                            // Indented by four spaces.
        style = plot.style_stepline                           // Indented by eight spaces.
)                                                             // No indentation.
```

Expressions inside local code blocks can also use line wrapping. A local block requires indenting each line that belongs to its scope by four spaces or a tab relative to the local block’s header. Therefore, we recommend indenting any wrapped lines inside local blocks by a larger indentation than that of the block’s scope for readability. For example:
