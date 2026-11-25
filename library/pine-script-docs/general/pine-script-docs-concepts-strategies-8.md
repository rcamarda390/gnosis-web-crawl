---
title: "Strategies: Broker emulator"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Broker emulator."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-9.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Broker emulator.

## Broker emulator

TradingView uses a [broker emulator](https://www.tradingview.com/support/solutions/43000786181/) to simulate trades while running a strategy script. Unlike brokers in real-world trading, the broker emulator fills a strategy’s orders using only the available chart data by default. Consequently, it executes orders on historical bars after a bar closes. Similarly, depending on the selected [calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), the earliest point at which it can fill orders on realtime bars is after a new tick. For detailed information about this behavior, refer to the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page.

Because the broker emulator uses only price data from the chart by default, it makes default assumptions about intrabar price movement when filling orders on historical bars. The emulator analyzes the opening, high, low, and closing prices of chart bars to infer historical intrabar activity using the following logic:
- If the opening price of a bar is closer to the high than it is to the low, the emulator assumes that the market price moved in this order: open → high → low → close.
- If the opening price of a bar is closer to the low than it is to the high, the emulator assumes that the market price moved in this order: open → low → high → close.
- When filling price-based orders (all orders except [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md)), the emulator assumes that no gaps exist inside each chart bar; it considers any price within the bar’s range as a valid level for filling pending orders.
- If the market price crosses a price-based order’s level during the gap between one bar’s closing time and the next bar’s opening time, the emulator assumes that intrabar data does not exist within the gap. Rather than filling the order at the specified price in that case, the emulator fills the order at the opening price of the bar following the gap.

## Broker emulator (cont. 1)

The following image labels the OHLC values of a few historical bars using numbers 1-4 to demonstrate the broker emulator’s default assumptions about intrabar price movement. The “1” label represents the bar’s first tick, and the “4” label represents the last tick:

## Adjusting historical bar detail

Users with Premium and Ultimate [plans](https://www.tradingview.com/pricing/) can override the broker emulator’s chart-based assumptions and increase the level of intrabar detail on historical bars, allowing for more precise order fills in the strategy’s backtest. To enable high historical bar detail, select the “High” option from the strategy’s [Bar detalization](https://www.tradingview.com/support/solutions/43000786180/) settings, which are available in the “Settings/Properties” tab and at the top of the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) below the chart. Programmers can also configure a strategy to use high historical detail by default by including use_bar_magnifier = true in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

If a strategy enables high historical detail, the broker emulator retrieves open, high, low, and close prices from the bars on a suitable lower timeframe, when possible, to increase the number of ticks available for estimating price action and filling orders on historical bars. This setting also allows the script to perform multiple additional executions on each historical bar, depending on the selected [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings. See the [Altering calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section below to learn more.
