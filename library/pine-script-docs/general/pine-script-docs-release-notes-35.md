---
title: "Release notes: December 2021"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: December 2021."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-36.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: December 2021.

## December 2021

#### Linefills

The space between lines drawn in Pine Script can now be filled! We've added a new linefill drawing type, along with a number of functions dedicated to manipulating it. Linefills are created by passing two lines and a color to the linefill.new() function, and their behavior is based on the lines they're tied to: they extend in the same direction as the lines, move when their lines move, and are deleted when one of the two lines is deleted.

New linefill-related functions:
- [array.new_linefill()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.new_linefill)
- [linefill()](https://www.tradingview.com/pine-script-reference/v5/#fun_linefill)
- [linefill.delete()](https://www.tradingview.com/pine-script-reference/v5/#fun_linefill.delete)
- [linefill.get_line1()](https://www.tradingview.com/pine-script-reference/v5/#fun_linefill.get_line1)
- [linefill.get_line2()](https://www.tradingview.com/pine-script-reference/v5/#fun_linefill.get_line2)
- [linefill.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_linefill.new)
- [linefill.set_color()](https://www.tradingview.com/pine-script-reference/v5/#fun_linefill.set_color)
- [linefill.all()](https://www.tradingview.com/pine-script-reference/v5/#var_linefill.all)

#### New functions for string manipulation

## December 2021 (cont. 1)

Added a number of new functions that provide more ways to process strings, and introduce regular expressions to Pine Script:
- [str.contains(source, str)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.contains) - Determines if the source string contains the str substring.
- [str.pos(source, str)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.pos) - Returns the position of the str string in the source string.
- [str.substring(source, begin_pos, end_pos)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.substring) - Extracts a substring from the source string.
- [str.replace(source, target, replacement, occurrence)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.replace) - Contrary to the existing [str.replace_all()](https://www.tradingview.com/pine-script-reference/v5/#fun_str.replace_all) function, str.replace() allows the selective replacement of a matched substring with a replacement string.
- [str.lower(source)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.lower) and [str.upper(source)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.upper) - Convert all letters of the source string to lower or upper case:
- [str.startswith(source, str)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.startswith) and [str.endswith(source, str)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.endswith) - Determine if the source string starts or ends with the str substring.
- [str.match(source, regex)](https://www.tradingview.com/pine-script-reference/v5/#fun_str.match) - Extracts the substring matching the specified [regular expression](https://en.wikipedia.org/wiki/Regular_expression#Perl_and_PCRE).

#### Textboxes
