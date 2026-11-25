---
title: "Repainting: For Pine Script programmers"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/repainting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Repainting: For Pine Script programmers."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-4.md
---

# Repainting

> Source: https://www.tradingview.com/pine-script-docs/concepts/repainting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Repainting: For Pine Script programmers.

## For Pine Script programmers

As discussed above, not all forms of repainting behavior must be avoided at all costs, nor is all potential repainting behavior necessarily avoidable. We hope this page helps you better understand the dynamics at play so that you can design your trading tools with these behaviors in mind. This page's content should help make you aware of common coding mistakes that produce misleading repainting results.

Whatever your design decisions are, if you [publish](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) your script, explain the script to traders so they can understand how it behaves.

This page covers three broad categories of repainting causes:
- [Historical vs realtime calculations](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md)
- [Plotting in the past](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md)
- [Dataset variations](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md)

## Fluid data values

Historical data does not include records of intermediary price movements on bars; only [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values (OHLC).

On realtime bars (bars running when the instrument's market is open), however, the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values are not fixed; they can change values many times before the realtime bar closes and its HLC values are fixed. They are fluid. This leads to a script sometimes working differently on historical data and in real time, where only the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) price will not change during the bar.

Any script using values like [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) in realtime is subject to producing calculations that may not be repeatable on historical bars — thus repaint.

Let's look at this simple script. It detects crosses of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value (in the realtime bar, this corresponds to the current price of the instrument) over and under an [EMA](https://www.tradingview.com/support/solutions/43000592270):

```
//@version=6
indicator("Repainting", "", true)
ma = ta.ema(close, 5)
xUp = ta.crossover(close, ma)
xDn = ta.crossunder(close, ma)
plot(ma, "MA", color.black, 2)
bgcolor(xUp ? color.new(color.lime, 80) : xDn ? color.new(color.fuchsia, 80) : na)
```
