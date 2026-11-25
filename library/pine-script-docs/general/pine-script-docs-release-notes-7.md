---
title: "Release notes: April 2026"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: April 2026."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-8.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: April 2026.

## April 2026

#### Multiline strings

We’ve added support for [multiline strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md). A multiline string is a literal “string” value enclosed by three pairs of quotation marks (e.g., """...""") or apostrophes (e.g., '''...'''). Unlike [single-line string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) syntax (e.g., "..."), which typically defines a literal string on a single line of code, the multiline syntax can define a literal string across multiple visible code lines.

All code between the """ or ''' delimiters in a multiline string definition represents literal text. Each code line between the delimiters defines a separate text line for the string. The resulting string automatically includes the newline control character between each separate line; it does not require the \n [escape sequence](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) to insert the character at those points. For example:

```
//@version=6
indicator("Multiline string demo")

//@variable A multiline string enclosed by `"""` delimiters.
string multilineStr = """This is a multiline string.
Each of these code lines literally represents a separate line of text.
The newline character is automatically included before each new line.
We do not have to manually add the `\\n` escape sequence to separate the lines."""

// Log the string's text in the Pine Logs pane on the first bar.
if barstate.isfirst
    log.info(multilineStr)
```

Likewise, multiline strings automatically include all spaces used for indentation in the code, regardless of the code blocks that include their definitions. For example:

## April 2026 (cont. 1)

```
//@version=6
indicator("Indentation in multiline strings demo")

//@variable A multiline string with indentation defined in the global scope.
string globalIndentedStr = """No indentation.
Also no indentation.
 Indented by one space.
    Indented by four spaces.
            Indented by 12 spaces.
"""

if barstate.islastconfirmedhistory
    //@variable A multiline string with indentation defined in a local block.
    //          Although the block requires four spaces of indentation for its statements, the string itself does not.
    //          Any indentation in the definition is still included literally in the string.
    string localIndentedStr = """---
No indentation.
    Indented by four spaces.
    """

    // Concatenate both strings and display the result in a label.
    label.new(bar_index, 0, globalIndentedStr + localIndentedStr, textalign = text.align_left)
```

Expressions can use multiline strings as operands and arguments, just like single-line strings. Therefore, programmers can use the multiline string syntax to create unique [line wrapping](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) formats in their code. For example:

```
//@version=6
indicator("Line wrapping expressions with multiline strings demo")

//@variable A string formed by concatenating three multiline strings.
string concatenated = """String 1
""" + """String 2
""" + '''String 3
'''

// Log the resulting string's text in the Pine Logs pane on the first bar.
if barstate.isfirst
    log.info(concatenated)
```

See the [Multiline strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) section of the [Strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) page to learn more about multiline strings and how they differ from single-line strings.

#### Updated editor settings
