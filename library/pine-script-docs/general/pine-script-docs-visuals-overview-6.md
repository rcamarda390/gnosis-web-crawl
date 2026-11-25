---
title: "Overview: Limitations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Limitations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-7.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Limitations.

## Limitations

Scripts can plot visuals only in the global scope. Unlike drawings, plots cannot be included in the local scopes of [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), or [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), and plot calls can only accept variables and literals that are declared globally. However, a script can still create visuals that [plot conditionally](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) by using [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values for a plot’s series or color arguments, thus hiding the plot on certain bars.

While plot visuals are well suited for displaying dynamically-calculated series, those that support text, like [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) and [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), cannot display dynamic text. The parameters of these functions accept “const string” arguments, so the same text displays on all the bars, and it cannot change during execution or be an [input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) value, unlike the text supported in [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md).

Plots can be offset into the past or future, but only by a fixed number of bars. This makes plotted shapes, for example, suitable for marking [Williams fractals](https://www.tradingview.com/support/solutions/43000591663/), which confirm after a known number of bars, but unsuitable for marking more complex types of events that confirm after an arbitrary number of bars.

## Limitations (cont. 1)

Each script instance can create a maximum of 64 plots. Depending on the complexity of the plot and its arguments, one function call can count more than once towards the [plot count limit](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md). See the [plot limits](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page for more information.

## Drawing visuals

Pine drawings display in a script’s pane, and provide the flexibility to represent graphical data beyond plotting series. The following elements are classified as drawing visuals:
- [Lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md)
- [Polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md)
- [Linefills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md)
- [Boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md)
- [Labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md)
- [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md)

Drawings are objects, unlike [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), which are serial visuals, so calling a drawing function does not create a visual that always returns a persistent result on every bar in the dataset. Instead, a drawing function references one instance of a drawing object, which can be at an arbitrary location relative to the bar on which the script called the function.

Since drawings are not serialized, scripts can call the same drawing function several times on one bar to create multiple drawings at different locations on the chart at once.

Each drawing visual has its own namespace with built-in functions for creating and managing the drawing objects. Most drawing parameters accept “series” types, which allows the visuals to use dynamic positions, colors, styles, etc. Drawing parameters support [input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) values and complex expressions as arguments, and can update these arguments as the script executes from bar to bar. Drawings like labels, boxes, and tables can also display dynamic text.
