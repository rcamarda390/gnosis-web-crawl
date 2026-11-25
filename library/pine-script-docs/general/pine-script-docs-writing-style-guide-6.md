---
title: "Style guide: Line wrapping (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/style-guide
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Style guide: Line wrapping (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide-5.md
---

# Style guide

> Source: https://www.tradingview.com/pine-script-docs/writing/style-guide · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Style guide: Line wrapping (cont. 4).

## Line wrapping (cont. 4)

```
//@version=6
indicator("Multiline string style demo")

//@variable A string created using multiline syntax.
string multilineStr = """
This string spans multiple lines in the editor, but it's considered part of a single line of code.

All parts of the code here, including line breaks, represent literal text.

Starting the definition in non-indented code can help readability, because any indentation,
    <- such as this
        <- or this
is automatically included in the string.
"""

//@variable References an array of strings created using multiline syntax.
var array<string> multiStrArray = array.from(
"""When defining multiline strings inside expressions,
such as function calls,
""",

"""starting each string on a separate, non-indented line in the editor can help promote readability."""
)

// Draw labels to display text from the multiline string and array of strings on the last historical bar.
if barstate.islastconfirmedhistory
    label.new(bar_index, 0, multilineStr, textalign = text.align_left)
    label.new(bar_index, 0, multiStrArray.join(), style = label.style_label_up, textalign = text.align_left)
```

## Vertical alignment

Vertical alignment using tabs or spaces can be useful in code sections containing many similar lines such as constant declarations or inputs. They can make mass edits much easier using the Pine Editor's multi-cursor feature (ctrl + alt + 🠅):

```
// Colors used as defaults in inputs.
color COLOR_AQUA  = #0080FFff
color COLOR_BLACK = #000000ff
color COLOR_BLUE  = #013BCAff
color COLOR_CORAL = #FF8080ff
color COLOR_GOLD  = #CCCC00ff
```

## Explicit typing

Including the type of variables when declaring them is not required. However, it helps make scripts easier to read, navigate, and understand. It can help clarify the expected types at each point in a script's execution and distinguish a variable's declaration (using =) from its reassignments (using :=). Using explicit typing can also make scripts easier to [debug](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md).

[

Next

#### Debugging](/pine-script-docs/writing/debugging)

## On this page[

- Introduction](#introduction)[
- Naming Conventions](#naming-conventions)[
- Script organization](#script-organization)[
- <license>](#license)[
- <version>](#version)[
- <declaration_statement>](#declaration_statement)[
- <import_statements>](#import_statements)[
- <constant_declarations>](#constant_declarations)[
- <inputs>](#inputs)[
- <function_declarations>](#function_declarations)[
- <calculations>](#calculations)[
- <strategy_calls>](#strategy_calls)[
- <visuals>](#visuals)[
- <alerts>](#alerts)[
- Spacing](#spacing)[
- Line wrapping](#line-wrapping)[
- Vertical alignment](#vertical-alignment)[
- Explicit typing](#explicit-typing)
