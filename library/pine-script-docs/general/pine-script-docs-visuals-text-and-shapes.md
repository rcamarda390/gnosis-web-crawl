---
title: "Text and shapes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-2.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes.

## Introduction

Pine Script® features five different ways to display text or shapes on the chart:
- [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar)
- [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape)
- [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow)
- Labels created with [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new)
- Tables created with [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.new) (see [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md))

## Introduction (cont. 1)

Which one to use depends on your needs:
- Tables can display text in various relative positions on a chart, which do not move as users zoom in or scroll the chart horizontally. Their content is not tethered to bars. In contrast, text displayed with [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) or [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) is always tethered to a specific bar, so it will move with the bar's position on the chart. See the page on [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) for more information on them.
- Three elements can display pre-defined shapes: [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) and labels created with [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new).
- [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) cannot display text, only up or down arrows.
- [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) can display non-dynamic text on any bar or all bars of the chart.
- [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) can only display one character while [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) can display strings, including line breaks.
- [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) can display a maximum of 500 labels on the chart. Its text can contain dynamic text, or “series strings”. Line breaks are also supported in label text.

## Introduction (cont. 2)

- While [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) can display text at a fixed offset in the past or the future, which cannot change during the script's execution, each [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call can use a “series” offset that can be calculated on the fly.
