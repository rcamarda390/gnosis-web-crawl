---
title: "Release notes: November 2024 (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: November 2024 (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-17.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: November 2024 (cont. 1).

## November 2024 (cont. 1)

Several new features and behaviors come with this version’s release:
- Scripts can now call request.*() functions with “series string” arguments for the parameters that define the requested context, meaning a single request.*() call can change its requested data feed on any historical bar. Additionally, it is now possible to call request.*() functions inside the local scopes of [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), and exported [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) functions. See the [Dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](https://www.tradingview.com/concepts/other-timeframes-and-data/) page to learn more.
- Values of the “bool” type are now strictly true or false. They are never [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) in v6. Additionally, the [or](https://www.tradingview.com/pine-script-reference/v6/#kw_or) and [and](https://www.tradingview.com/pine-script-reference/v6/#kw_and) operators now feature short-circuit (“lazy”) evaluation. If the first expression of an [or](https://www.tradingview.com/pine-script-reference/v6/#kw_or) operation is true, or the first expression of an [and](https://www.tradingview.com/pine-script-reference/v6/#kw_and) operation is false, the script does not evaluate the second expression because it is not necessary to determine the result. These improvements help boost the runtime efficiency of scripts that rely on “bool” values and conditional expressions.

## November 2024 (cont. 2)

- The size property of [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) and the text_size property of [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) and [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) now support “int” values in addition to the size.* constants. These “int” values represent sizes in typographic points, offering a more granular and wide range of text size possibilities.
- The new text_formatting parameter of the [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new), [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new), and [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.cell) functions determines whether the object’s displayed text is bold, italicized, or both. It accepts one of these three new text.* constants: [text.format_bold](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_bold), [text.format_italic](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_italic), [text.format_none](https://www.tradingview.com/pine-script-reference/v6/#const_text.format_none). To modify a drawing object’s text_formatting property, use the corresponding *set_text_formatting() functions.
- [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) no longer stop calculating and raise an error when they reach the 9000 trade limit while not using Deep Backtesting mode. Instead, they trim the oldest orders to make space for new ones. The trimmed orders are not visible in the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), but that does not change the strategy’s simulation. To retrieve the trade index of the earliest non-trimmed order, use the [strategy.closedtrades.first_index](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.closedtrades.first_index) variable.
