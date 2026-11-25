---
title: "Colors: color.from_gradient() (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/colors
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Colors: color.from_gradient() (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-7.md
---

# Colors

> Source: https://www.tradingview.com/pine-script-docs/visuals/colors · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Colors: color.from_gradient() (cont. 3).

## color.from_gradient() (cont. 3)

Note that:
- The signal plot uses the same base colors and gradient as in our previous example. We have however increased the width of the line from the default 1 to 2. It is the most important component of our visuals; increasing its width is a way to give it more prominence, and ensure users are not distracted by the band, which has become busier than it was in its original, flat beige color.
- The fill must remain unobtrusive for two reasons. First, it is of secondary importance to the visuals, as it provides complementary information, i.e., the duration for which the signal has been in bull/bear territory. Second, since fills have a greater z-index than plots, the fill will cover the signal plot. For these reasons, we make the fill’s base colors fairly transparent, at 70, so they do not mask the plots. The gradient used for the band starts with no color at all (see the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) used as the argument to bottom_color in the [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.from_gradient) call), and goes to the base bull/bear colors from the inputs, which the conditional endColor variable contains.
- We provide users with distinct bull/bear color selections for the line and the band.
- When we calculate the gradientStep variable, we use [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) on [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) because in early bars of the dataset, when the condition tested has not occurred yet, [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) will return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). Because we use [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz), the value returned is replaced with zero in those cases.

## Mixing transparencies

In this example we take our CCI indicator in another direction. We will build dynamically adjusting extremes zone buffers using a Donchian Channel (historical highs/lows) calculated from the CCI. We build the top/bottom bands by making them 1/4 the height of the DC. We will use a dynamically adjusting lookback to calculate the DC. To modulate the lookback, we will calculate a simple measure of volatility by keeping a ratio of a short-period ATR to a long one. When that ratio is higher than 50 of its last 100 values, we consider the volatility high. When the volatility is high/low, we decrease/increase the lookback.

Our aim is to provide users of our indicator with:
- The CCI line colored using a bull/bear gradient, as we illustrated in our most recent examples.
- The top and bottom bands of the Donchian Channel, filled in such a way that their color darkens as a historical high/low becomes older and older.
- A way to appreciate the state of our volatility measure, which we will do by painting the background with one color whose intensity increases when volatility increases.

This is what our indicator looks like using the light theme:

And with the dark theme:
