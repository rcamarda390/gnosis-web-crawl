---
title: "Chart information: Prices and volume (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Prices and volume (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-3.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Prices and volume (cont. 1).

## Prices and volume (cont. 1)

Pine Script also includes multiple variables that store values derived from available OHLC data, including the following:
- [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2): Stores the average of the bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) values ((high + low) / 2).
- [hlc3](https://www.tradingview.com/pine-script-reference/v6/#var_hlc3): Stores the average of the bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values ((high + low + close) / 3).
- [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4): Stores the average of the bar’s [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values ((open + high + low + close) / 4).
- [hlcc4](https://www.tradingview.com/pine-script-reference/v6/#var_hlcc4): Stores a weighted average of the bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values ((high + low + close + close) / 4).

Note

If a bar contains only a single price rather than complete OHLC prices, each of these price-based variables stores that value. If no volume data is available for a bar, the value of the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) variable is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

## Prices and volume (cont. 2)

Some chart types do not display OHLC prices, but their datasets still contain those prices. For example, a [line chart](https://www.tradingview.com/support/solutions/43000745271/) displays only one price per bar. However, the variables that access bar prices still use the available OHLC values from the underlying dataset.

On non-standard charts, such as [Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436/) or [Renko](https://www.tradingview.com/support/solutions/43000502284/), variables that access price data store the chart’s synthetic prices, not the instrument’s actual prices. Therefore, logic that uses these variables can yield different results on these charts.

On tick charts that use the “1T” timeframe, scripts can also use the [bid](https://www.tradingview.com/pine-script-reference/v6/#var_bid) and [ask](https://www.tradingview.com/pine-script-reference/v6/#var_ask) variables to access the current bid and ask prices. The bid is the highest price that an active buyer is willing to pay for the instrument at its current value, and the ask is the lowest price that an active seller is willing to accept at the current value. On timeframes higher than “1T”, the value of these variables is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
