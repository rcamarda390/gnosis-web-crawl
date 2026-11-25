---
title: "pine-script-docs errors--CE10117: Revising or removing comments"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Revising or removing comments."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-3.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Revising or removing comments.

## Revising or removing comments

Programmers might assume that reducing the length of the comments in their scripts or removing them altogether reduces the size of the compiled code. However, the compiler discards all comments during translation, because their main purpose is to provide extra information in the source code for script readers. Therefore, reducing or removing comments has no effect on the compiled code.

For example, the simple script below contains multiple comments that document what each part of the code does:

```
//@version=6
indicator("Removing comments demo")

// Define the input length factor for the RSI and RMA calculations.
int lengthInput = input.int(14, "Length", minval = 2)

// Calculate the RSI.
float rsi = ta.rsi(close, lengthInput)
// Calculate the RMA of the RSI using the same length.
float ma = ta.rma(rsi, lengthInput)
// Add the RMA of the difference between the MA and the RSI for the final smoothed output.
float smoothed = ma + ta.rma(rsi - ma, lengthInput)

// Plot the RSI and the smoothed RSI in a separate pane.
plot(rsi, "RSI", color.blue)
plot(smoothed, "Smoothed RSI", color.orange)
```

If we remove all the comments from the script, the source code becomes visibly shorter. However, because the compiler excludes comments automatically, the version of the code below translates to the same compiled result as the previous code:

```
//@version=6
indicator("Removing comments demo")

int lengthInput = input.int(14, "Length", minval = 2)

float rsi = ta.rsi(close, lengthInput)
float ma = ta.rma(rsi, lengthInput)
float smoothed = ma + ta.rma(rsi - ma, lengthInput)

plot(rsi, "RSI", color.blue)
plot(smoothed, "Smoothed RSI", color.orange)
```

## Revising or removing comments (cont. 1)

NoteThe same principle applies to [compiler annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md). Although annotations are special comments that can specify extra information for a script, the compiler does not include annotation text directly in a script’s IL translation. The information from annotations is processed separately. Therefore, it does not contribute to a script’s compiled size.

## Removing whitespaces and merging code lines

Pine Script code uses whitespace characters, including standard spaces and line terminators, to separate expressions and statements, organize code on multiple text lines, and visually delimit code blocks. However, the IL translation of a script uses a compact format, without most whitespace delimiters, to represent the script’s structure. Therefore, removing spaces between items in the source code does not affect the script’s compiled size. Likewise, the size is not affected by merging multiple statements onto a single code line and separating them with commas.

For example, the following script lists statements across multiple lines of code. The source code includes space separators, [line-wrapped](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) expressions, and multiple blank lines:

```
//@version=6
indicator("Removing whitespaces and merging code lines demo", overlay = true)

int lengthInput1 = input.int(
    14, "Fast MA length", minval = 2
)

int lengthInput2 = input.int(
    28, "Slow MA length", minval = 2
)

float ma1 = ta.sma(close, lengthInput1)

float ma2 = ta.sma(close, lengthInput2)

bool condition = (
        ma1 > ma2
    and ma1 > ma1[1]
    and ma2 > ma2[1]
)

plot(ma1, "Fast MA", color.orange)
plot(ma2, "Slow MA", color.purple)

bgcolor(
    condition ? color.new(color.green, 80) : na,
    title = "Condition highlight"
)
```

The modified script version below removes multiple space separators and blank lines, eliminates line wrapping, and groups the statements onto fewer lines. Although the code is visually shorter and more compact, its IL form is identical to that of the previous version, because the compiler already discards the spaces and line terminators automatically while translating the code:
