---
title: "Strategies: ​calc_on_every_history_tick​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​calc_on_every_history_tick​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-49.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-51.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​calc_on_every_history_tick​ (cont. 2).

## ​calc_on_every_history_tick​ (cont. 2)

The visibility of values within each historical bar depends on the selected level of [historical bar detail](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). If the strategy uses high historical detail, it determines the high, low, close, and volume values available on each tick by requesting data from a lower timeframe. Otherwise, if the strategy uses the default level of detail, the values available on each tick depend on the [broker emulator’s assumptions](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) about the price action within the historical bar. The following tables describe the values stored by the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) variables on each tick in a historical bar when using the default level of detail, based on the assumed order of price action within the bar:

Open → High → Low → Close

|  Tick |  high |  low |  close |  volume |
|  1 |  Open |  Open |  Open |  Total volume * 0.25 |
|  2 |  High |  Open |  High |  Total volume * 0.5 |
|  3 |  High |  Low |  Low |  Total volume * 0.75 |
|  4 |  High |  Low |  Close |  Total volume |

Open → Low → High → Close

|  Tick |  high |  low |  close |  volume |
|  1 |  Open |  Open |  Open |  Total volume * 0.25 |
|  2 |  Open |  Low |  Low |  Total volume * 0.5 |
|  3 |  High |  Low |  High |  Total volume * 0.75 |
|  4 |  High |  Low |  Close |  Total volume |

## ​calc_on_every_history_tick​ (cont. 3)

Note that:
- Variables that store values calculated from the chart’s OHLCV data also update on each tick based on these assumptions. For example, if the second tick of the current historical bar is at the high, the value of the [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4) variable equals (open + open + high + high) / 4. However, the value still equals (open + high + low + close) / 4 on the bar’s final tick.

The following example demonstrates a strategy that enters trades on the ticks within historical bars when using the “On history bar tick” execution setting. The script declares two persistent variables named openTime and firstPrice to track time and price information from the first tick on which it executes in each historical bar. On each tick where the openTime value does not match the bar’s opening time, the script reassigns that variable to store the current timestamp, then reassigns the firstPrice variable to hold the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value (i.e., the current price) for that tick.

The script uses the firstPrice value and the 10-bar highest and lowest prices to control order placement commands. On each tick where the current price is less than the firstPrice value and not equal to the current highest or lowest price, the script calls the [strategy.entry](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place a long market order, then calls the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command to place take-profit and stop-loss orders at the highest and lowest values:
