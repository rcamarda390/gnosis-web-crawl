---
title: "Strategies: Adjusting historical bar detail (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Adjusting historical bar detail (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-10.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Adjusting historical bar detail (cont. 1).

## Adjusting historical bar detail (cont. 1)

The following example illustrates how changing the level of historical bar detail can enhance the behavior of [limit orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). The script below creates entry and exit limit orders, named “Buy” and “Exit”, on the first bar whose opening time equals or exceeds an input timestamp. For visual reference, the script highlights the chart’s background in orange when it places the orders, and it draws two horizontal [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) at the order prices. The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement does not include use_bar_magnifier = true. Therefore, the broker emulator uses only chart data to determine when it can fill both orders by default:

## Adjusting historical bar detail (cont. 2)

```
//@version=6
strategy("Default historical detail demo", overlay = true, behind_chart = false)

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

## Adjusting historical bar detail (cont. 3)

If we apply this script to a weekly “NASDAQ:MSFT” chart, the broker emulator fills the “Buy” order one bar after the script creates the orders, then fills the “Exit” order several bars later. On the bar where the “Buy” order fills, the open is closer to the high than it is to the low, so the emulator assumes that the price moved from open to high, high to low, then low to close. Consequently, the emulator infers that after the market price crossed below the blue line, triggering the “Buy” order, it did not move back up and touch the fuchsia line to trigger the “Exit” order on the same bar. In other words, the strategy could not enter and exit the position in the same week, according to the broker emulator’s assumptions:

If we include use_bar_magnifier = true in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement, the strategy enables high historical detail by default. When this setting is active on a weekly chart, the broker emulator retrieves open, high, low, and close prices from the daily timeframe. The bars on the daily timeframe show that, contrary to the broker emulator’s default assumption, the market price did move to the “Exit” order’s price after triggering the “Entry” order in the same week. Therefore, the emulator can fill both orders on the same weekly bar in this case. Below, we show the strategy’s result on the weekly chart after enabling high historical detail, alongside the bars on the daily chart with the entry and exit points annotated:
