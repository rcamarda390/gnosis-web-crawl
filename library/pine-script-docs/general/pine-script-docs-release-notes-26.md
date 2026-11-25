---
title: "Release notes: December 2022"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: December 2022."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-27.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: December 2022.

## December 2022

#### Pine Objects

Pine objects are instantiations of the new user-defined composite types (UDTs) declared using the [type](https://www.tradingview.com/pine-script-reference/v5/#kw_type) keyword. Experienced programmers can think of UDTs as method-less classes. They allow users to create custom types that organize different values under one logical entity. A detailed rundown of the new functionality can be found in our [User Manual's page on objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md).

A new function was added:
- [ticker.standard()](https://www.tradingview.com/pine-script-reference/v5/#fun_ticker.standard) - Creates a ticker to request data from a standard chart that is unaffected by modifiers like extended session, dividend adjustment, currency conversion, and the calculations of non-standard chart types: Heikin Ashi, Renko, etc.

New strategy.* functions were added:
- [strategy.opentrades.entry_comment()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.entry_comment) - The function returns the comment message of the open trade's entry.
- [strategy.closedtrades.entry_comment()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.entry_comment) - The function returns the comment message of the closed trade's entry.
- [strategy.closedtrades.exit_comment()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.exit_comment) - The function returns the comment message of the closed trade's exit.

## November 2022

Fixed behaviour of [math.round_to_mintick()](https://www.tradingview.com/pine-script-reference/v5/#fun_math.round_to_mintick) function. For 'na' values it returns 'na'.

## October 2022

Pine Script now has a new, more powerful and better-integrated editor. Read [our blog](https://www.tradingview.com/blog/en/new-vsc-style-pine-script-editor-34159/) to find out everything to know about all the new features and upgrades.

New overload for the [fill()](https://www.tradingview.com/pine-script-reference/v5/#fun_fill) function was added. Now it can create vertical gradients. More info about it in the [blog post](https://www.tradingview.com/blog/en/pine-script-vertical-gradients-33586/).

A new function was added:
- [str.format_time()](https://www.tradingview.com/pine-script-reference/v5/#fun_str.format_time) - Converts a timestamp to a formatted string using the specified format and time zone.

## September 2022

The text_font_family parameter now allows the selection of a monospace font in [label.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_label.new), [box.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.new) and [table.cell()](https://www.tradingview.com/pine-script-reference/v5/#fun_table.cell) function calls, which makes it easier to align text vertically. Its arguments can be:
- [font.family_default](https://www.tradingview.com/pine-script-reference/v5/#const_font.family_default) - Specifies the default font.
- [font.family_monospace](https://www.tradingview.com/pine-script-reference/v5/#const_font.family_monospace) - Specifies a monospace font.

The accompanying setter functions are:
- [label.set_text_font_family()](https://www.tradingview.com/pine-script-reference/v5/#fun_label.set_text_font_family) - The function sets the font family of the text inside the label.
- [box.set_text_font_family()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.set_text_font_family) - The function sets the font family of the text inside the box.
- [table.cell_set_text_font_family()](https://www.tradingview.com/pine-script-reference/v5/#fun_table.cell_set_text_font_family) - The function sets the font family of the text inside the cell.
