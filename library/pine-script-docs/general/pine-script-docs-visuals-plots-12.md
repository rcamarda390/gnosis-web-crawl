---
title: "Plots: Merging two indicators (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: Merging two indicators (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-11.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: Merging two indicators (cont. 1).

## Merging two indicators (cont. 1)

Note that:
- We have added levels using [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) to situate both signals.
- In order for both signal lines to oscillate on the same range of 100, we divide the [TSI](https://www.tradingview.com/support/solutions/43000592290) value by 2 because it has a 200 range (-100 to +100). We then shift this value up by 150 so it oscillates between 100 and 200, making 150 its centerline.
- The manipulations we make here are typical of the compromises required to bring two indicators with different scales in the same visual space, even when their values, contrary to [MACD](https://www.tradingview.com/support/solutions/43000502344), are bounded in a fixed range.

[

Previous

#### Lines and boxes](/pine-script-docs/visuals/lines-and-boxes)[

Next

#### Tables](/pine-script-docs/visuals/tables)

## On this page[

- Introduction](#introduction)[
- plot() parameters](#plot-parameters)[
- Plotting conditionally](#plotting-conditionally)[
- Value control](#value-control)[
- Color control](#color-control)[
- Levels](#levels)[
- Offsets](#offsets)[
- Plot count limit](#plot-count-limit)[
- Scale](#scale)[
- Merging two indicators](#merging-two-indicators)
