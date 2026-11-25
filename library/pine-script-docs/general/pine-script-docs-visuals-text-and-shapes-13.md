---
title: "Text and shapes: Text formatting (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Text formatting (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-14.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Text formatting (cont. 2).

## Text formatting (cont. 2)

The example below creates a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) and [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the last available bar. The label displays a string representation of the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value. The single-cell table displays a string representing the price and percentage difference between the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) and [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) values. The label’s text size is defined by a [string input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) that returns the value of a built-in size.* constant, and the table’s text size is defined by an [integer input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md). Additionally, the script creates a [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) that visualizes the range from the highest to lowest price over the last 20 bars. The box displays custom text, with a constant text_size of 19, to show the distance from the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value to the current highest or lowest price. The two [Boolean inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) specify whether all three drawings apply bold and italic text formats to their displayed text:
