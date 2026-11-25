---
title: "Levels: Fills between levels (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/levels
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Levels: Fills between levels (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md
---

# Levels

> Source: https://www.tradingview.com/pine-script-docs/visuals/levels · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Levels: Fills between levels (cont. 1).

## Fills between levels (cont. 1)

Note that:
- We have now used the return value of our [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function calls, which is of the [hline](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) special type. We use the plus50Hline, plus25Hline, zeroHline, minus25Hline and minus50Hline variables to store those “hline” IDs because we will need them in our [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) calls later.
- To generate lighter color shades for the background colors, we declare a fillColor() function that accepts a color and returns its 90 transparency. We use calls to that function for the color arguments in our [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) calls.
- We make our [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) calls for each of the four different fills we want, between four different pairs of levels.
- We use [color.teal](https://www.tradingview.com/pine-script-reference/v6/#const_color.teal) in our second fill because it produces a green that fits the color scheme better than the [color.green](https://www.tradingview.com/pine-script-reference/v6/#const_color.green) used for the 25 level.

 [

Previous

####   Fills  ](/pine-script-docs/visuals/fills) [

Next

####  Lines and boxes   ](/pine-script-docs/visuals/lines-and-boxes)

## On this page[

- hline() levels](#hline-levels)[
- Fills between levels](#fills-between-levels)
