---
title: "Strings: Multiline strings (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Multiline strings (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-5.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Multiline strings (cont. 2).

## Multiline strings (cont. 2)

This same behavior also applies when defining multiline strings within indented code blocks or line-wrapped expressions. All lines in a multiline string definition after the first include every leading space, starting from column 0 in the Pine Editor. They do not include only the spaces starting from the indentation level of the enclosing code.

For example, the following script defines a multiline string inside an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure and displays the string’s text in a label. Each new line in the string definition starts with four leading spaces to align with the indentation of the structure’s local block. The string definition treats these leading spaces as literal characters, not as syntax to indicate the local block. Therefore, the text in the label includes four-space indentation for all lines after the first:

```
//@version=6
indicator("Multiline strings in local blocks demo")

if barstate.islastconfirmedhistory
    //@variable A multiline string defined in a local block.
    //          The string does not exclude the spaces used for block indentation.
    //          Consequently, each subseqent text line in the string starts with four spaces.
    string localMultiStr = """This line is not indented.
    This line has four leading spaces.
        This line has four additional leading spaces."""

    // Draw a label to display the string's defined text.
    label.new(
        bar_index, 0, localMultiStr,
        style = label.style_label_center,
        size = 30, textalign = text.align_left
    )
```

## Multiline strings (cont. 3)

Multiline string definitions can include the same characters as those that define the enclosing delimiters (""" or ''') directly in their character sequences. Unlike a [single-line string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) definition, which must prefix the " or ' character with a backslash (\) to include it literally if it matches the enclosing characters, a multiline string definition does not require a backslash to include the " or ' character if:
- The character does not occur three consecutive times in the string’s sequence without other characters separating the occurrences.
- There is at least one other character or line break between the last " or ' character and the end of the string.

For example, the following code block demonstrates equivalent literal strings that represent quoted text. The first string uses single-line syntax, and the second uses multiline syntax. The single-line syntax requires a backslash before each " character because it also uses that character for its enclosing delimiters. By contrast, the multiline syntax does not require a backslash before each " character in this example, because no part of the defined character sequence literally matches the enclosing """ delimiters:

```
//@variable A literal string, with quotes, defined using single-line syntax.
//          This example requires `\"` to include `"` in the string,
//          because that character matches the enclosing delimiters.
string quoted1 = " \"Some quoted text\" "

//@variable An equivalent literal string defined using multiline syntax.
//          Although the definition uses `"` characters in the enclosing delimiters, using `\"` is *optional*,
//          because a single `"` in the string does not match the enclosing `"""` sequences.
string quoted2 = """ "Some quoted text" """
```
