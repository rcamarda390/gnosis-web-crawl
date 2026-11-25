---
title: "Style guide: Line wrapping (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/style-guide
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Style guide: Line wrapping (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide-6.md
---

# Style guide

> Source: https://www.tradingview.com/pine-script-docs/writing/style-guide · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Style guide: Line wrapping (cont. 2).

## Line wrapping (cont. 2)

Line wrapping is also useful when working with long [single-line strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md). For example, instead of defining a lengthy string on a single line of code, programmers can split that string into smaller parts and [concatenate](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) them using the [+](https://www.tradingview.com/pine-script-reference/v6/#op_+) operator to wrap the expression across multiple lines for readability:

```
//@version=6
indicator("Defining a long string across multiple lines demo")

//@variable A single, long string created by concatenating three smaller single-line strings.
// These wrapped lines are indented by five spaces. If enclosed in parentheses, they can use four spaces instead.
var string newString = "This is one long string result that is defined "
     + "across multiple lines of code by concatenating smaller strings. "
     + "When output, the text appears without line breaks until we include the \n newline escape sequence."

if barstate.isfirst
    // Output the `newString` result in the Pine Logs pane.
    log.info(newString)
```

It is possible to use multiple line wrapping styles within the same script and even within the same statement, as shown in the first example above. However, to keep the code organized and easy to read, we recommend maintaining a consistent line wrapping style within the same script where possible. For instance, programmers can choose to align wrapped lines to their nearest tab space, or to apply minimal wrapping only when the length of a line exceeds the Pine Editor’s line length guide.

This example script shows a consistent line wrapping style that lists each argument in a function call on a wrapped line indented by four spaces. It wraps each call’s closing parenthesis on a separate line without indentation to align it vertically with the beginning of the expression and signify the end of the wrapped code:

## Line wrapping (cont. 3)

```
//@version=6
indicator("Consistent line wrapping style demo")

//@variable The number of values to show in the plot, counting backwards from the last bar.
int lengthInput = input.int(
    defval = 10,
    title = "Show last",
    minval = 1
)

// Plot the last `lengthInput` values of the `close` series.
plot(
    series = close,
    title = "Close",
    color = color.blue,
    linewidth = 3,
    show_last = lengthInput
)
```

Similar line-wrapping behaviors apply to [multiline strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md), which can span multiple visible lines in the code. All parts of the code between a multiline string’s """ or ''' delimiters, including leading spaces and line breaks, represent literal text. Pine treats expressions that use multiline strings as part of a single code line, similar to other types of line-wrapped code. See the [Line wrapping](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) section of the [Script structure](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) page for an example.

For readability, it is often helpful to define multiline strings separately in the global scope, or in line-wrapped expressions with no indentation. For example:
