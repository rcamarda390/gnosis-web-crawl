---
title: "Strategies: Adjusting historical bar detail (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Adjusting historical bar detail (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-11.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Adjusting historical bar detail (cont. 4).

## Adjusting historical bar detail (cont. 4)

```
//@version=6
strategy("High historical detail demo", overlay = true, behind_chart = false, use_bar_magnifier = true)

//@variable The minimum opening timestamp for the bar on which to place the orders.
int orderTime = input.time(timestamp("08 April 2024 00:00"), "Order time")

// Declare variables to reference the lines for the entry and exit levels.
var line buyLine = na
var line exitLine  = na

//@variable Translucent orange for the bar on which the script creates the orders, and `na` on all other bars.
color orderColor = na

// Logic to place and visualize the orders
if time[1] < orderTime and time >= orderTime
    // Calculate the order price levels.
    float buyPrice  = hl2 - (high - low)
    float exitPrice = buyPrice + (high - low) * 0.25

    // Place the "Buy" limit order at the `buyPrice` level.
    strategy.entry("Buy", strategy.long, limit = buyPrice)
    // Place the "Exit" limit order at the `exitPrice` level.
    strategy.exit("Exit", "Buy", limit = exitPrice)

    // Set the `orderColor` value to a translucent orange for the chart's background.
    orderColor := #ff980033
    // Initialize horizontal lines to visualize the order prices.
    buyLine  := line.new(bar_index, buyPrice,  bar_index + 1, buyPrice,  color = #2962ff, width = 2)
    exitLine := line.new(bar_index, exitPrice, bar_index + 1, exitPrice, color = #d500f9, width = 2)

// Extend the horizontal lines to the current bar when the position closes.
if ta.change(strategy.closedtrades) > 0
    buyLine.set_x2(bar_index)
    exitLine.set_x2(bar_index)

// Highlight the chart's background on the order bar.
bgcolor(orderColor)
```

Note that:
- We used the [Horizontal line](https://www.tradingview.com/support/solutions/43000518124/), [Vertical line](https://www.tradingview.com/support/solutions/43000518093/), and [Callout](https://www.tradingview.com/support/solutions/43000516978/) drawing tools to annotate the daily chart on the right.

Note

## Adjusting historical bar detail (cont. 5)

A strategy’s “Bar detalization” setting does not affect the level of bar detail on the “1S” or “1T” timeframes. The broker emulator always analyzes one tick per bar on a “1T” chart, and four ticks per bar on a “1S” chart.

Scripts can request a maximum of 200,000 bars from any lower timeframe. Due to this limitation, the requested datasets for some symbols and timeframes might not include intrabar coverage for early bars on the chart. The broker emulator uses its [default assumptions](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) when filling orders on bars that do not have intrabar data on the requested timeframe.
