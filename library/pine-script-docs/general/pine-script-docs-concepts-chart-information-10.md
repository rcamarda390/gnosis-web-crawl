---
title: "Chart information: Symbol information (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Symbol information (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-11.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Symbol information (cont. 1).

## Symbol information (cont. 1)

The available syminfo.* variables include the following:
- [syminfo.ticker](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.ticker): Stores a string representing the dataset’s symbol without the exchange prefix. For example, the value is "AAPL" for a NASDAQ:AAPL chart, "BTCUSD" for a BITSTAMP:BTCUSD chart, and "ES1!" for a CME_MINI_DL:ES1! chart.
- [syminfo.prefix](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.prefix): Stores a string representing the symbol’s broker/exchange identifier. For example, the value is "NASDAQ" for a NASDAQ:AAPL chart, "BITSTAMP" for a BITSTAMP:BTCUSD chart, and "CME_MINI_DL" for a CME_MINI_DL:ES1! chart.
- [syminfo.root](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.root): Stores a string representing the instrument’s root code if the symbol refers to a futures contract or another applicable derivative. Otherwise, it stores the same value as [syminfo.ticker](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.ticker). For example, the value is "ZW" for wheat futures symbols such as ZW1! and ZWU2026.
- [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid): Stores a string representing the ticker identifier (ticker ID) of the chart’s dataset, or of a requested dataset if the script uses it in the expression argument of a request.*() call. The ticker ID contains the dataset’s symbol with the exchange prefix (e.g., "NASDAQ:AAPL"). The string can also contain information about dataset modifiers, such as extended hours, dividend adjustments, and currency conversion. Programmers can retrieve the dataset’s ticker ID without modifiers by passing this variable to the [ticker.standard()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.standard) function.

## Symbol information (cont. 2)

- [syminfo.main_tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.main_tickerid): Stores a string representing the ticker ID of the main dataset on which the script runs. Unlike [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid), this variable does not store a different value when used in a request.*() call’s expression argument. Therefore, scripts can use this variable to retrieve the current chart’s ticker ID while executing data requests.
- [syminfo.basecurrency](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.basecurrency): Stores a string representing the instrument’s base currency if the current symbol refers to a Forex pair, a cryptocurrency pair, or a derivative instrument based on a currency pair. Otherwise, it stores an empty string. For example, the variable’s value is "EUR" for any EURJPY pair, "BTC" for any BTCUSDT pair, "CAD" for CME:6C1! futures, and "" for NASDAQ:AAPL stock.
- [syminfo.currency](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.currency): Stores a string representing the currency of the instrument’s quoted prices, or "NONE" if the dataset’s values do not represent currency amounts. For example, the value is "JPY" for a EURJPY pair, "USD" for NASDAQ:AAPL stock, and "NONE" for the TVC:US10Y bond yield dataset.
- [syminfo.country](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.country): Stores a string representing the two-letter country code of the instrument’s exchange or data provider, or an empty string if the exchange is not linked to a specific country. For example, the value is "US" for NASDAQ:AAPL, "GB" for LSE:AAPL, and "" for BITSTAMP:BTCUSD.
