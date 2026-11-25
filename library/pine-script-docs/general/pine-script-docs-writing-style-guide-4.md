---
title: "Style guide: Spacing"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/style-guide
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Style guide: Spacing."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide-5.md
---

# Style guide

> Source: https://www.tradingview.com/pine-script-docs/writing/style-guide · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Style guide: Spacing.

## Spacing

A space should be used on both sides of all operators, except unary operators (-1). A space is also recommended after all commas and when using named function arguments, as in plot(series = close):

```
int a = close > open ? 1 : -1
var int newLen = 2
newLen := min(20, newlen + 1)
float a = -b
float c = d > e ? d - e : d
int index = bar_index % 2 == 0 ? 1 : 2
plot(close, color = color.red)
```

## Line wrapping

[Line wrapping](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) can make long lines of code easier to read by defining a single line of code across multiple lines in the script. Generally, scripts can wrap lines using any indentation length that is not a multiple of four, because the four-space or tab indentation defines [local blocks](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md) in Pine.

However, if part of a wrapped line is enclosed in parentheses ( ) or square brackets [ ], that code can use any number of spaces for indentation without restriction, including zero or a multiple of four. For example:

## Line wrapping (cont. 1)

```
//@version=6
indicator("Line wrapping demo")

// A wrapped line that is *not* enclosed in parentheses or brackets can use any indentation *except* a multiple of four.
float closeDiff =
  close                         // Indented by two spaces.
  - close[1]                    // Indented by two spaces.

// A wrapped line that *is* enclosed in parentheses *can* use multiples of four spaces for indentation.
float percentChange = (
    closeDiff) / close[         // Indented by four spaces.
    1] * 100                    // Indented by four spaces.

// Within the same expression or statement, each wrapped line can use different indentation lengths.
// The parentheses or brackets enclosing wrapped lines can also be placed on separate lines.
color plotColor = percentChange > percentChange[
    1                           // Indented by four spaces.
] ? color.rgb(                  // No indentation.
  76, 175, 80                   // Indented by two spaces.
 ) : color.rgb(                 // Indented by one space.
        255, 82, 82             // Indented by eight spaces.
    )                           // Indented by four spaces.

plot(
 percentChange, title = "Percent change",   // Indented by one space.
   color = plotColor,                       // Indented by three spaces.
    linewidth = 2,                          // Indented by four spaces.
        style = plot.style_histogram,       // Indented by eight spaces.
      format = format.percent               // Indented by six spaces.
)                                           // No indentation.
```
