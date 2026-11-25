---
title: "Strings: Single-line strings (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Single-line strings (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-3.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Single-line strings (cont. 1).

## Single-line strings (cont. 1)

Note that:
- The script also uses a single-line literal string to specify the title argument of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement.
- Only the " and ' ASCII characters are valid enclosing characters for literal strings. Other Unicode characters, such as U+FF02 (Fullwidth Quotation Mark), are not allowed in enclosing delimiters.
- The timestamp in square brackets ([ and ]) at the start of the logged message is an automatic prefix showing the log’s time in the chart’s [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). For more information, refer to the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page.

A single-line string definition can also use the enclosing " or ' character within its character sequence, but only if it includes a single backslash (\) before each instance of the character to mark it as a literal character instead of a string boundary.

For example, the following script version logs the text "Hello world!" in the Pine Logs pane, with quotation marks included, because the string definition uses \" to insert literal quotation marks:

```
//@version=6
indicator("Quotes in single-line strings demo")

if barstate.isfirst
    // Log `"Hello world!"` on the first bar.
    // The `\"` sequences in the defined string insert literal `"` characters.
    log.info("\"Hello world!\"")
```

See the [Escape sequences](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) section below to learn more about the behavior of the \ character in literal strings.

Notice

In Pine v6, programmers can use line wrapping to define single-line literal strings across multiple code lines, where each wrapped line has an indentation of one or more spaces. However, the resulting character sequence adds only one space to the start of the wrapped lines, and it does not automatically add line terminators.

## Single-line strings (cont. 2)

This line-wrapping behavior is deprecated; future versions of Pine Script will not support it. Therefore, rather than defining a single-line string across multiple code lines, we recommend either of the following:
- Splitting the string into smaller strings, then [concatenating](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) those strings using line-wrapped [+](https://www.tradingview.com/pine-script-reference/v6/#op_+) operations. See the [Line wrapping](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) section of our [Style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) for an example.
- Defining a [multiline string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) instead. See the next section to learn more.
