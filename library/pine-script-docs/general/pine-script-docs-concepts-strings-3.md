---
title: "Strings: Multiline strings"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Multiline strings."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-4.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Multiline strings.

## Multiline strings

A multiline string is a literal character sequence enclosed by three pairs of ASCII quotation marks (e.g. """...""") or apostrophes (e.g., '''...'''). This syntax offers convenience for defining literal strings that represent multiline text. All parts of a multiline string definition between the enclosing """ or ''' delimiters can occupy separate code lines and use any amount of indentation. The definition automatically adds the newline control character (U+000A) before each new line to insert a line terminator into the resulting string’s sequence.

NoteAlthough a multiline string can occupy multiple visible code lines in the Pine Editor, it is still considered part of a single-line expression, similar to other types of [line-wrapped](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) code.

For example, the following script defines a multiline string representing the text Hello and world! on separate text lines, then displays the result in a [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) on the last historical bar. The string automatically includes three newline characters – one before Hello, one before world!, and one before the end – because those parts of the sequence occupy separate lines in the string’s definition:

```
//@version=6
indicator("Multiline strings demo", overlay = true)

//@variable A string representing the text `Hello` and `world!` on separate text lines.
//          This multiline string is equivalent to the single-line string `"\nHello\nworld!\n"`
string helloStr = """
Hello
world!
"""

// Create a label to display the string's text on the last historical bar.
if barstate.islastconfirmedhistory
    label.new(
        bar_index + 10, close, helloStr,
        style = label.style_label_center,
        size = 30, textalign = text.align_left
    )
```

## Multiline strings (cont. 1)

Note that:
- The enclosing characters of a multiline string cannot contain any other characters between them. For instance, changing the enclosing """ delimiter to " " " in this example causes a compilation error.
- Single-line strings can also represent multiline text if their definitions explicitly insert newline characters with the \n [escape sequence](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md). For example, the single-line string "\nHello\nworld!\n" is equivalent to the multiline string defined in this code.

Multiline string definitions treat all code between the enclosing """ or ''' delimiters, including any space characters used for indentation, as literal text. If the separate lines in a multiline string definition contain leading spaces, the lines of text represented by the string include those spaces as well.

For example, the script below defines a multiline literal string with different numbers of leading spaces on each line, then displays the result in a label on the last historical bar. As shown below, the displayed lines of text preserve all the leading spaces included in the string definition:

```
//@version=6
indicator("Indentation in multiline strings demo")

//@variable A string representing multiline text indented by spaces.
//          This multiline string is equivalent to the following single-line string:
//          `"\n0 leading spaces\n 1 leading space\n    4 leading spaces\n        8 leading spaces\n"`
string indentedText = """
0 leading spaces
 1 leading space
    4 leading spaces
        8 leading spaces
"""

// Create a label to display the string's text on the last historical bar.
if barstate.islastconfirmedhistory
    label.new(
        bar_index, 0, indentedText,
        style = label.style_label_center,
        size = 30, textalign = text.align_left
    )
```
